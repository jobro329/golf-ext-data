"""Split rounds_ext.csv into the four compact tables stored in the Claude project (data/ext_*.csv).

The single CSV (~14 MB) is too big for the project's space limit; these four tables rebuild to exactly the same
rows, and the model's history_build.py reads them directly. Run after validate.py passes:
  python scripts/split_tables.py output/rounds_ext.csv output/project_tables

Cleaning (same as history_build.clean_ext, Dec 2026):
  - a (tournament, round, par) group with fewer than 20 golfers = partial / odd-par rounds -> dropped
  - two-course rounds (two big par groups, e.g. Australian Open R1-R2) are KEPT. Before Dec 2026 the off-mode
    course was dropped, which lost half the field. ext_scores.csv carries par_adj = this row's par minus the
    event-round par in ext_event_rounds.csv (0 for almost every row).
  - Alfred Dunhill Links R1-R3 are KEPT (the model pools them into one rotation field).
"""
import os
import sys

import pandas as pd

MIN_GROUP = 20


def main(src, out):
    os.makedirs(out, exist_ok=True)
    X = pd.read_csv(src, dtype={"player_id": str, "tournament_id": str})
    n0 = len(X)
    k = ["tournament_id", "round"]
    size = X.groupby(k + ["par"]).player_id.transform("size")
    X = X[size >= MIN_GROUP].copy()
    mode = X.groupby(k).par.transform(lambda v: v.mode().iloc[0])
    X["par_adj"] = (X.par - mode).astype(int)
    print(f"cleaning: kept {len(X):,} of {n0:,} rows; second-course rows (par_adj != 0): {int((X.par_adj != 0).sum()):,}")
    ev = X.assign(par=mode).groupby(k).agg(year=("year", "first"), tour=("tour", "first"),
                                           tournament_name=("tournament_name", "first"),
                                           start_date=("start_date", "first"), par=("par", "first")).reset_index()
    pl = X.drop_duplicates("player_id")[["player_id", "player_name"]]
    pe = X.drop_duplicates(["tournament_id", "player_id"])[["tournament_id", "player_id", "position"]]
    sc = X[["tournament_id", "round", "player_id", "score", "par_adj"]]
    # round-trip check: the four tables must rebuild the cleaned rows exactly (names: one spelling per id)
    back = sc.merge(ev, on=k).merge(pl, on="player_id").merge(pe, on=["tournament_id", "player_id"])
    back["par"] = back.par + back.par_adj
    cols = [c for c in X.columns if c != "par_adj"]
    kk = ["tournament_id", "round", "player_id"]
    a = X[cols].drop(columns=["player_name"]).sort_values(kk).reset_index(drop=True)
    b = back[cols].drop(columns=["player_name"]).sort_values(kk).reset_index(drop=True)
    if len(a) != len(b) or not a.astype(str).equals(b.astype(str)):
        sys.exit("round-trip check failed: tables do not rebuild rounds_ext.csv")
    ev.to_csv(f"{out}/ext_event_rounds.csv", index=False)
    pl.to_csv(f"{out}/ext_players.csv", index=False)
    pe.to_csv(f"{out}/ext_positions.csv", index=False)
    sc.to_csv(f"{out}/ext_scores.csv", index=False)
    print(f"wrote 4 tables to {out}: {len(sc):,} scores, {len(ev):,} event-rounds, {len(pl):,} players")


if __name__ == "__main__":
    main(*sys.argv[1:3])
