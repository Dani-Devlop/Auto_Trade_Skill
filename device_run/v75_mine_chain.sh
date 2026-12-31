#!/bin/sh
# v75 MD4+MF7 chained mining (bounded, resumable, R97 self-terminating)
cd /root/ats
python3.8 scripts/v75_grid_device.py \
  --cand data/knowledge/knowledge_candidates_v75md.jsonl \
  --prereg docs/preregistration/v75_md_mining_prereg.json \
  --preregsha docs/preregistration/v75_md_mining_prereg.sha16 \
  --results data/universe/grid_v75md_results.jsonl \
  --summary data/universe/grid_v75md_summary.json \
  --budget-min 240 >> /root/forward_state/logs/v75_mine_md.log 2>&1
echo "MD_LEG_DONE rc=$? at $(date -u +%FT%TZ)" >> /root/forward_state/logs/v75_mine_chain.log
python3.8 scripts/v75_grid_device.py \
  --cand data/knowledge/knowledge_candidates_v75mf.jsonl \
  --prereg docs/preregistration/v75_mf_mining_prereg.json \
  --preregsha docs/preregistration/v75_mf_mining_prereg.sha16 \
  --results data/universe/grid_v75mf_results.jsonl \
  --summary data/universe/grid_v75mf_summary.json \
  --budget-min 240 >> /root/forward_state/logs/v75_mine_mf.log 2>&1
echo "MF_LEG_DONE rc=$? at $(date -u +%FT%TZ)" >> /root/forward_state/logs/v75_mine_chain.log
echo "V75_MINE_CHAIN_DONE" >> /root/forward_state/logs/v75_mine_chain.log
