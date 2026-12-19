[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/aurorabelle788/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65-v1/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/aurorabelle788/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65-v1/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

# The Funniest Excuse for Missing a Meeting

Entry for the make.fun bounty [The Funniest Excuse for Missing a Meeting](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65): one English sentence, at most 20 words, that an employee could actually say to their boss after forgetting an important meeting.

`main.py` (Python 3, standard library only, no network) deterministically writes the excuse to `/output/entry.txt`. Before writing, it validates the line against the published limits: UTF-8, a single line and single sentence, at most 150 characters and at most 20 words.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --check    # prints character/word counts and the line
python3 main.py out.txt    # writes to a custom path instead
```

## License

MIT — see [LICENSE](LICENSE).
