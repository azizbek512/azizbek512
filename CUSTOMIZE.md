# Deployment & CV Update Guide (`azizbek512/azizbek512`)

This repository powers the GitHub profile at **https://github.com/azizbek512**.

All personal links, avatar, focus, projects, and certificates are configured. The only remaining placeholder is the downloadable CV PDF.

---

## 1. Activating Direct CV PDF Download

1. Export your resume as `Azizbek_CV.pdf` and copy it into `assets/cv/Azizbek_CV.pdf`.
2. In `README.md`, `README.uz.md`, and `README.ru.md`, replace `./assets/cv/README.md` with `./assets/cv/Azizbek_CV.pdf` and change `PDF_Placeholder` to `PDF`.
3. Commit and push to `main`.

---

## 2. GitHub Actions Automation

After pushing to GitHub with a token that includes the `workflow` scope:
1. Open **Settings → Actions → General → Workflow permissions**, enable **Read and write permissions**, and save.
2. Open the **Actions** tab and run **Generate Contribution Snake** and **Update Live GitHub Stats** once manually (`Run workflow`). Both will then stay updated automatically every day.
