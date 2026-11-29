# Wallpaper Vault

These are the wallpapers I use in my Hyprland setup. I keep them here so I can grab the originals when I switch machines or change my desktop.

- [Browse and download wallpapers on Arklogs](https://arklogs-motion.vercel.app/wallpapers/)
- [Browse the original files on GitHub](./wallpapers)

This is a curated collection. Original artists and rights holders retain their rights. Existing source and artist information in the filenames has been kept where present.

## Add a wallpaper

Upload a JPG, PNG, WebP, AVIF, or GIF to the wallpapers folder on main. Subfolders work too. Arklogs reads the collection from GitHub when the gallery opens. GitHub may take a short time to refresh.

The thumbnails folder contains smaller WebP previews. A preview mirrors its original path under wallpapers and appends .webp to the full filename. For example, wallpapers/blue-hour.jpg uses thumbnails/blue-hour.jpg.webp. Arklogs falls back to the original when a preview is missing.

GitHub Actions automatically updates colors.json when wallpapers change. Arklogs reads these tags after the workflow finishes. Each wallpaper may match multiple colors.

## Blapples collection

The 30 wallpapers in [wallpapers/blapples](./wallpapers/blapples) were randomly selected from the [Blapples wallpaper collection](https://github.com/Blapples/wallpapers/tree/058f235c1406d66517141cca1ace9ed54459b3fc). Their original image bytes and filenames were preserved where the filesystem permits.
