# Maintaining the profile

Edit the PR table, links and headings directly in the root README. The generator only replaces content inside the paired HTML comments. Project captions and demo URLs live in `projects.py`, package names and purposes in `metrics.py`, and the artwork and timeline in `art.py`. Change the corresponding alt text in `build.py` when you edit the artwork.

Use Python 3.12 from the repository root.

```sh
python -m pip install -r showcase/requirements.txt
python showcase/build.py            # Rebuild offline from the last snapshot
python -m unittest discover -s showcase
python showcase/build.py --refresh  # Fetch current public data and rebuild
```

The [refresh workflow](../.github/workflows/refresh-profile.yml) runs daily at 06:23 UTC and can also be started manually. It updates the snapshot, generated sections and local SVGs together. A failed fetch, incomplete calendar or mismatched package total stops publication. No third-party image host or personal token is required.

- **Activity** uses the latest 365 dates in the [public GitHub calendar](https://github.com/users/Krrishkumar125/contributions). An active day has at least one contribution. Orange marks the latest longest consecutive run in the window.
- **Merged PRs** count [public PRs merged outside my own account](https://github.com/search?q=author%3AKrrishkumar125+is%3Apr+is%3Amerged+is%3Apublic+-user%3AKrrishkumar125&type=pullrequests), grouped by owner and repository. The table is curated. The [benchmark](https://github.com/datacontract/datacontract-cli/pull/1863#issuecomment-7418197580) is one MAX check in the maintainer's test.
- **Downloads** use the 30 dates returned by the [npm downloads API](https://api.npmjs.org/downloads/point/last-month/claim-once). Each card shows a daily series scaled to its own peak, marked in orange. Downloads include automated installs and are not unique users.
- **Fonts** are embedded subsets of the existing [Geist fonts](../scripts/fonts/OFL.txt) under the SIL Open Font License.
