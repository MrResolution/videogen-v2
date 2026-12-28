# Research: what viewers care about

Every new video starts with research, before Claude suggests anything. With a title, it looks at what people already watch, ask and get wrong about that topic. Without one, it looks at what Canadians care about right now and suggests three titles from that. It takes a couple of minutes and shapes the angle, the hook and the script.

| Source | What it gives | Setup |
|---|---|---|
| **YouTube** | The most-watched videos, their titles, and what viewers say in the comments | A free key, once (below) |
| **Web search** | Recent Canadian surveys, news and official facts | None |
| **Reddit** | People's own words and worries | You paste in a thread. Reddit blocks automated tools, so Claude doesn't try to read it |

Without a YouTube key everything still works, with web search alone.

## Add a YouTube key (once, about five minutes)

1. Go to [console.cloud.google.com](https://console.cloud.google.com), sign in and create a project.
2. Open **APIs & Services → Library**, find **YouTube Data API v3** and choose **Enable**.
3. Open **Credentials → Create credentials → API key**. Edit the key and restrict it to YouTube Data API v3.
4. In this folder, copy `.env.example` to a new file named `.env` and paste the key after `YOUTUBE_API_KEY=`.

Put the key in that file yourself. Don't paste it into a chat. `.env` stays on your computer.

The free allowance is about 100 searches a day; an episode uses 2 or 3.

## Rules for the results

- YouTube lets titles and comments be kept for at most 30 days, so the raw results stay in `.research/`, outside the shared repository, and are deleted after 28.
- `research.md` in the episode folder holds findings **in our own words**: patterns, questions and links, never copied comments, names or titles.
- Learn from what works. Never copy another creator's title, script, story or thumbnail.
