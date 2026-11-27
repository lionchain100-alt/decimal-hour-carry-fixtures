# Decimal-hour carry and notation fixtures

An independent educational reference by Leon Reed, maker of Calculator Toolkit. Eight synthetic decimal durations check conversion to the nearest minute, including an hour carry and a half-minute boundary. No employee records or private application code are included.

## Why the units matter

7:45 means465 minutes and7.75 decimal hours. A decimal7.45 means447 minutes, or7h27m:18 minutes less. Multiply the full decimal duration by60, round the total minutes, then divide that integer into hours and a0–59 minute remainder. For1.9999 hours,119.994 minutes rounds to120, or2h00m. At0.025 hours,1.5 minutes rounds upward to2.

Three exact20-minute durations total60 minutes. Three displayed0.33-hour values sum to0.99 hours, which rounds back to59 minutes. Add original minute counts before rounding the display.

Related interface: [Decimal Hours Calculator](https://calculator-toolkit.com/decimal-hours-calculator/). Disclosure:I make the linked product. These are arithmetic examples, not wage rules, payroll certification or an employer's record.

## Files and reproduction

Save `decimal-carry-fixtures.csv` and `verify_decimal_carry.py` together. Run `python verify_decimal_carry.py` with Python3 and no dependencies. Decimal arithmetic uses ROUND_HALF_UP at the final whole-minute step. CSV input is kept separate from expected output fields; this small deterministic fixture set is not an AI benchmark. The verifier checks8 cases, the18-minute notation difference, the separate-row rounding example, and invalid negative/colon inputs. The expected remainder always lies between0 and59.

## License

MIT covers only this newly authored educational code, synthetic CSV and documentation. Copyright2026 Leon Reed. No production source, site license or protected capability is changed. The fixtures deliberately show a single explicit rounding convention; a destination with a different convention must be checked separately.
