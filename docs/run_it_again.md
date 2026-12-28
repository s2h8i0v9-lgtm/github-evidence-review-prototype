# How to run it again

**Synthetic data. Not a hiring tool.** [Back to the README](../README.md)

1. Open a new incognito chat in the Claude app. Turn off web search, connectors and past-chat search.
2. Choose Sonnet 5.6 at medium effort.
3. Paste one full file from [benchmark/inputs/](../benchmark/inputs/) or [swap_tests/inputs/](../swap_tests/inputs/) and send it. Use a new chat for every run.
4. Work in a copy of the repository, so that the original reports stay unchanged. Save each reply as a text file over the matching report, with the same file name, such as `benchmark/reports/sonnet_medium_E1_run1.txt` or `swap_tests/reports/E1_V1_run1.txt`. Use the copy button under the reply, so that the table keeps its `|` marks.
5. In the copy, run `python3 scripts/check_reports.py` and `python3 scripts/check_swaps.py`. On Windows, the command may be `python` instead of `python3`.
6. Enter the levels in the spreadsheet in [totals/](../totals/).

Results may differ from the ones reported here.
