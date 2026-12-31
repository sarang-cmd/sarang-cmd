# Repository rules

These rules keep the profile README honest and the repo easy to maintain.

## Content

1. **Tell the truth.** Every project, number, feature and link must match the project's repository or live site. Do not invent projects, stars, users, dates or testimonials.
2. **Use real screenshots only.** Capture the live project or reuse a screenshot from its own repo. No mockups, no generated pictures of apps, no edited UI.
3. **Stay personal.** Write like Sarang talks about the work. Avoid hype, generic marketing lines and filler sections.
4. **No fake badges or stats.** A badge is allowed only when it shows something real, such as a release or a license. Do not add visitor counters, streak cards or top language cards.
5. **Keep links working.** Every link and image must load. Check the README after edits.
6. **Link public work only.** Private or unreleased projects, such as Flow, get a short mention and no link.
7. **Share only public details.** Name, age, school, city and the contact links already on the profile are fine. Nothing else.

## Writing style

- Use plain English and short sentences.
- Write in the active voice.
- **Never use em dashes or en dashes.** Use commas, colons, full stops or "to" for ranges. ASCII hyphens are fine in code, flags and names.
- Avoid emoji and all caps.

## Files and images

- Keep one profile README: `README.md`. Do not add competing readme variants.
- Put images in `docs/screenshots/` and use WebP.
- Make sure the page reads well on both light and dark GitHub themes. Avoid HTML colors and theme specific images.
- Do not commit build output, caches or editor junk. `.gitignore` covers the common cases.

## Commits and pull requests

- One change per pull request when you can.
- Write a clear commit message. No em dashes or en dashes in commit messages either.
- Fill in the pull request template before you ask for review.

## Checks

```bash
python3 scripts/check_repo.py
```

The same script runs in GitHub Actions on every push and pull request.
