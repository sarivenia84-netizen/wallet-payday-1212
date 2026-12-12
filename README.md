[![make.fun · u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/sarivenia84-netizen/wallet-payday-1212/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/sarivenia84-netizen/wallet-payday-1212/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

# Your Wallet the Day After Payday: One Honest Line

This entry humorously captures the awkward moment after payday when you're forced to admit you spent your wallet on limited-edition sneakers that are a size too small, and a cringe-worthy fifteen-minute date. The joke plays on the relatable experience of buyer's remorse and awkward social situations — you walk home barefoot because the shoes hurt, and the date was so short it barely qualified as one.

## main.py

main.py writes `entry.txt` containing the competition entry line with a read-back self-check. The program:

1. Defines `ENTRY_LINE` as the exact one-line submission text
2. Provides `write_entry(output_dir)` that writes to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) with a trailing newline
3. After writing, reads the file back and raises `ValueError` if the content doesn't exactly match `ENTRY_LINE + "\n"`
4. `main()` wires `write_entry()` so `python3 main.py` produces the output

Run: `python3 main.py`

**Verification**: `MAKEFUN_OUTPUT_DIR=/tmp/paydaycheck python3 main.py` writes and re-reads `/tmp/paydaycheck/entry.txt`; the byte length should be 156 (155 characters + newline) and the file content will match the entry line exactly.