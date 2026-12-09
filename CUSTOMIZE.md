# Customization & Deployment Guide (`azizbek512/azizbek512`)

This repository powers the GitHub profile page at **https://github.com/azizbek512**.

---

## 1. Deploy to GitHub (5-Step Setup)

1. Go to **https://github.com/new** and create a **public** repository named exactly **`azizbek512`** (same as your username — GitHub will display *"You found a secret!"*).
2. Do **not** initialize it with a README (we already built everything here).
3. Push this directory to GitHub:
   ```bash
   cd /home/aziz/.gemini/antigravity/scratch/azizbek512
   git init -b main
   git add .
   git commit -m "feat: launch modern interactive GitHub profile"
   git remote add origin https://github.com/azizbek512/azizbek512.git
   git push -u origin main
   ```
4. In your GitHub repo, open **Settings → Actions → General → Workflow permissions**, select **Read and write permissions**, and click **Save**.
5. Open the **Actions** tab and run **Generate Contribution Snake** and **Update Live GitHub Stats** once manually (`Run workflow`). Both will then stay automatically synced every day.

---

## 2. Placeholder Checklist (Easy 2-Minute Swap)

Search for `TODO` or `Placeholder` across `README.md`, `README.uz.md`, and `README.ru.md`:

| Slot | Current Placeholder | Replace With |
| :--- | :--- | :--- |
| **Avatar Photo** | `assets/avatar-placeholder.svg` | Drop `assets/avatar.png` (square 400×400) and update `<img src="...">` |
| **CV / Resume PDF** | `assets/cv/README.md` | Drop `assets/cv/Aziz_CV.pdf` and update links |
| **Project Screenshots** | `assets/cards/*.svg` | Replace any SVG with a PNG/WebP screenshot (`1120×420` or `16:6` ratio works best) |
| **Contact Links** | `YOUR_EMAIL@example.com`, `YOUR-LINKEDIN-HANDLE`, `YOUR_TELEGRAM_HANDLE`, `YOUR_X_HANDLE` | Your real Email, LinkedIn, Telegram, and X URLs |
| **Portfolio URL** | `https://azizbek512.github.io` | Your live site or remove badge if unused |
| **Experience & Education** | `[Your Current / Recent Role]`, `[Your Degree]` | Your real work history, university, and location |
| **Blog RSS Feed** | `feed_list: "https://example.com/feed.xml"` in `.github/workflows/blog-posts.yml` | Your Medium / Dev.to / Hashnode / Substack RSS URL, then uncomment `schedule:` |

---

## 3. Quick GitHub Profile Polish Tips

- **Pin your top 6 repos** on `github.com/azizbek512` to match the showcase cards (`tensorgrad`, `E-Commerce-Platform-Chatbot`, `vulnyx-pentest-reports`, `bump-hunter`, `task-manager-web-application`, `e-commerce-olistDataset`).
- **Fix bio typo:** Your GitHub sidebar bio currently says `"Penetratsion Tester"` → update it to `"Penetration Tester"`.
- **Add repo descriptions & topics:** Several strong repos (`tensorgrad`, `bump-hunter`, `e-commerce-olistDataset`) currently have empty descriptions and topics on GitHub — adding 1-line descriptions improves recruiter & GitHub search visibility.
