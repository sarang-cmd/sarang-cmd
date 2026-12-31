# Contributing

Thanks for helping improve this repo. It holds Sarang's GitHub profile README, the screenshots shown in it, and the docs that keep it tidy.

## Ways to help

- Report a broken link, a wrong fact or an image that does not load. Open an issue with the bug report form.
- Fix a typo or make a sentence clearer. Small edits can go straight to a pull request.
- Suggest a rewrite of a section. Open an issue first so we can agree on the direction.
- Add or replace a screenshot. Use a real capture of the live project, not a mockup.

## Screenshots

The `Refresh screenshots` workflow recaptures the project screenshots. Run it from the Actions tab, or run the script locally:

```bash
npm install --no-save --no-package-lock playwright sharp
npx playwright install chromium
node scripts/refresh_screenshots.mjs
```

Screenshots that already exist in a project repo are downloaded from that repo. Postbox is captured from its live site. The live Study With Sarang page opens a welcome tour on a first visit, so its screenshot comes from its repo.

## Before you open a pull request

1. Read [RULES.md](RULES.md). It explains the content rules, including the no dash rule.
2. Keep claims true. Every number and feature must match the project's repo or live site.
3. Check that links and images load.
4. Run the checks:

   ```bash
   python3 scripts/check_repo.py
   ```

   To also check remote links (needs network access):

   ```bash
   python3 scripts/check_repo.py --remote
   ```

5. Fill in the pull request template.

## Project issues

This repo is only for the profile page. Bugs in LM Subs, Postbox, Sarang.md and other projects belong in their own repositories.

## Commits

Keep commits small and focused. Write a short message that says what changed, for example `Fix broken Postbox link` or `Update Sarang.md screenshot`.

By contributing, you agree that your work is released under the [MIT License](LICENSE), and you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
