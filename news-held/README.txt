Held news posts

This folder holds news posts that are written and checked but not published. The site is built from
docs/news/, so nothing here appears on agizeitgeist.com.

They wait here while John is away (from 2027-01-04). Each week a scheduled job drafts the weekly review
from the week's reading, puts it here, and lists it on one task in TimeAssembler. John answers yes or no
per post from his phone. On a yes, a second job moves the post into docs/news/ under the day it goes
live, draws its card, runs every one of the site's own checks, and pushes. On a no, it removes the draft.

- A post here is always a weekly review (kind: weekly-review): it reports the week and changes no
  number on the site. Anything that would change a measure, a line or the headline still waits for
  John in the usual way.
- story_date in a post's frontmatter is the last day of the week it reviews; the file name's date is
  the day it was drafted, and is replaced on publishing.
- A held post has no card yet; the card is drawn when it is published, because it shows the date.

The design, the tool and its rules: docs/held-news.md and tools/held-news/ in the timeassembler
repository.
