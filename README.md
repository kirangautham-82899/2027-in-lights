# 2027 in lights

A vision board made of fireworks. Type a wish for 2027, watch it light up the sky, plan it by month and save it as a wallpaper.

**[Open 2027 in lights](https://2027-in-lights.vercel.app)**

[![Three wishes glowing as fireworks above the numerals 2027, reflected in water at dawn](preview.jpg)](https://2027-in-lights.vercel.app)

It runs in the browser on a phone or a laptop. There is no account to create, and you can add it to your home screen to use it like an app, even offline.

## How to use it

1. **Make a wish.** Type it and press Launch, or say it with the microphone.
2. **Plan by category.** Open Goals to add wishes under Money, Career, Life, Health & fitness, Travel, Things to buy, Relationships, Learning, or a category of your own.
3. **Make it yours.** Click a firework to add a photo, a month, a short caption and small steps.
4. **Keep going.** Tick off steps, check in each month, and mark a wish when it comes true.
5. **Take it with you.** Save your sky as a wallpaper and see your wishes every day.

## Use it like an app

Open **Save → Get the app** for steps on your device.

- **Android, Chrome and Edge:** press Install. Your wishes come with you.
- **iPhone and iPad:** in Safari, tap Share, then Add to Home Screen. The Home Screen app keeps its own storage, so back up first and restore inside the app.

Once installed it opens without a connection, and the browser is far less likely to clear your wishes. Safari can delete a website's data after seven days without a visit, but not for an app on the Home Screen.

## What it can do

| Feature | What it does |
| --- | --- |
| Fireworks | Every category has its own shape and colour. Drag them anywhere in the sky. |
| Goals | All your wishes as a list, with examples to start from. |
| Photos | Upload, paste or drag in a picture. Five short steps explain how to use one from Pinterest. |
| Year view | Slide through the months, or press Play to watch the year launch in order. |
| Progress | Shows what to do next, and offers a monthly check-in. |
| Letter to December | Write to yourself now and open it on 31 December 2027. |
| Wallpapers | Phone (1179 × 2556), tablet (2048 × 2732) and laptop (2880 × 1800). |
| Video | Your wishes launching, sized for stories. |
| Calendar | A reminder in each wish's month, as an `.ics` file. |
| Music | Piano, music box, a blend of both, or a song from your own device. |

## Your privacy

Wishes, photos, letters and songs are stored in your own browser. They are not uploaded, and the site has no server or database of its own. The site asks the browser to keep this data rather than clear it when space runs low, and reminds you to back up now and then. This also means that:

- your wishes do not follow you to another device or browser
- clearing your browser data deletes them

To keep them safe or move them, use **Save → Back up**, then **Restore** on the other device. A song you added is not part of the backup.

Three features contact another service: fonts load from Google Fonts, the Pinterest link opens a Pinterest search for your wish, and some browsers send speech to their own service to turn it into text.

Visits are counted with Vercel Web Analytics, which uses no cookies and does not identify you. It records page views and a few anonymous actions, such as "Wish launched" or "Wallpaper saved". It never sees what you write.

## Good to know

- Many browsers block sound until you tap. If yours does, you will see an "Open with music" button first.
- The microphone button only appears in browsers that support speech recognition.
- If saving does not work inside an app such as WhatsApp or Instagram, open the link in Safari or Chrome.

## Run it yourself

Download this repository and open `index.html` in a browser. For the microphone and the most reliable storage, serve the folder locally:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`.

## How it is built

One HTML file with plain CSS and JavaScript. There is no framework, build step or package to install.

| File | Purpose |
| --- | --- |
| `index.html` | The whole app |
| `sw.js` | Lets the app open without a connection |
| `manifest.webmanifest`, `icon-*.png` | Name and icons for installing it on a home screen |
| `*/index.html` folders | Guide pages: how to make a vision board, 100 ideas, wallpapers, digital boards, 2027 goals, students and couples |
| `guides.css` | The look shared by the guide pages |
| `tools/make-guides.py` | Writes the guide pages and the sitemap. Edit the text there, run `python tools/make-guides.py`, and commit. Not published |
| `robots.txt`, `sitemap.xml` | Help search engines find the site |
| `preview.jpg` | The picture shown when the link is shared |
| `favicon.ico`, `apple-touch-icon.png` | Icons for browser tabs and phone home screens |

- **Canvas 2D** draws the sky, the fireworks, the wallpapers and the video frames
- **Web Audio** plays the music and firework sounds, generated live with no audio files
- **localStorage** keeps wishes, and **IndexedDB** keeps photos and songs
- A **service worker** saves the page for offline use. It fetches the latest version whenever you are online

## Deploy your own copy

It is a static page, so it works on any web host. For Vercel, run this inside the folder:

```bash
npx vercel --prod
```

Then replace `https://2027-in-lights.vercel.app` near the top of `index.html` with your own address, so shared links show the right preview.

## Music

"First Light" was written for this project. "Auld Lang Syne" is a traditional song, arranged here for music box and piano.
