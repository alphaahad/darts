# Permission request

Use this when a skill has no licence, an unclear licence, or comes from a post (see [CREDITS.md §7](../CREDITS.md#7-asking-an-author-for-permission)). Send it from your own account, at most twice, and never pressure the author. No reply means no.

---

Hi [name],

I help run Skilling, a free, non-commercial collection of AI agent skills where every skill is safety-reviewed and fully credited (https://github.com/alphaahad/skilling).

We'd love to include your skill **[skill name]** ([link]). It doesn't currently have a licence, so we can't share it without your permission.

Would you be happy for us to include it under the **MIT licence**, credited to you with a link back here? Alternatively, adding a licence file to your repository would let anyone reuse it.

If you'd rather we only link to it, or don't list it at all, that's completely fine. Thanks for making it!

[your name]

---

## After a yes

1. Save a record in `permissions/<skill-id>.md`: date, where the permission was given (link), the licence granted, and whether the author is happy for the record to be public.
2. Set `"basis": "permission"` and fill in `permission` in the skill's `source.json`.
