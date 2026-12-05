# Weekend backtest, trade[XYZ] stock perps (2026-12-05)

Isolated position opened at the Friday 20:00 ET last price, held through the weekend closure. Liquidation = approximate (1/L - 1/(2*maxLev)); traded 1h candles stand in for the mark price.

| market | weekends | median weekend range | max drop | max rise | median reopen gap | 5x long liq (whipsaw) | 5x short liq (whipsaw) | 10x long liq (whipsaw) | 10x short liq (whipsaw) |
|---|---|---|---|---|---|---|---|---|---|
| xyz:ANT | 5 (2026-10-30..2026-11-27) | 3.79% | 2.86% | 8.12% | 1.49% | 0 (0) | 0 (0) | 0 (0) | 1 (0) |
| xyz:NVDA | 29 (2026-05-15..2026-11-27) | 1.75% | 4.99% | 4.3% | 0.74% | 0 (0) | 0 (0) | 0 (0) | 0 (0) |
| xyz:SOXL | 17 (2026-08-07..2026-11-27) | 5.61% | 8.13% | 10.52% | 2.33% | 0 (0) | 0 (0) | 5 (4) | 4 (2) |
| xyz:SNDK | 29 (2026-05-15..2026-11-27) | 3.75% | 6.0% | 6.7% | 1.63% | 0 (0) | 0 (0) | 1 (1) | 2 (2) |
| xyz:MU | 29 (2026-05-15..2026-11-27) | 3.67% | 6.82% | 6.63% | 1.3% | 0 (0) | 0 (0) | 2 (2) | 4 (4) |
| xyz:MSTR | 29 (2026-05-15..2026-11-27) | 4.53% | 13.22% | 6.43% | 1.87% | 0 (0) | 0 (0) | 3 (3) | 2 (2) |
| xyz:DRAM | 29 (2026-05-15..2026-11-27) | 4.77% | 5.24% | 6.74% | 1.63% | 0 (0) | 0 (0) | 0 (0) | 0 (0) |
| xyz:GOOGL | 29 (2026-05-15..2026-11-27) | 1.53% | 4.69% | 2.88% | 0.5% | 0 (0) | 0 (0) | 0 (0) | 0 (0) |
| xyz:NBIS | 25 (2026-06-12..2026-11-27) | 4.51% | 6.54% | 12.09% | 1.66% | 0 (0) | 0 (0) | 3 (3) | 4 (2) |
| xyz:CRCL | 29 (2026-05-15..2026-11-27) | 3.72% | 11.19% | 5.51% | 1.53% | 0 (0) | 0 (0) | 3 (3) | 1 (1) |
| xyz:KORU | 17 (2026-08-07..2026-11-27) | 6.88% | 8.87% | 12.6% | 2.03% | 0 (0) | 0 (0) | 5 (4) | 5 (3) |
| xyz:TSLA | 29 (2026-05-15..2026-11-27) | 1.37% | 1.88% | 3.66% | 0.57% | 0 (0) | 0 (0) | 0 (0) | 0 (0) |

whipsaw = liquidated during the closure, but the price at the reopen was back on the safe side of the liquidation level.
