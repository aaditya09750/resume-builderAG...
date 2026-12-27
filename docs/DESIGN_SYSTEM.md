<div id="top"></div>

[Home](../README.md) › [Docs](README.md) › **Design System**

### Design System & Visual Tokens

![Palette](https://img.shields.io/badge/Primary-%230B0A0A-0B0A0A?style=for-the-badge)
![Gray](https://img.shields.io/badge/Band-%23F0F0F0-F0F0F0?style=for-the-badge&labelColor=4A4A4A)
![A4](https://img.shields.io/badge/Page-210mm_x_297mm_A4-4A4A4A?style=for-the-badge)

---

## Color Palette (`templates/resume-styled.html`)

Tokens derived directly from the original Canva PDF (`Aaditya Gunjal Resume.pdf`) and live Canva color pickers:

| CSS Variable | Hex | Role |
| :--- | :---: | :--- |
| `--bg` | `#FDFDFD` | Page canvas background and inverted `EXPERIENCE` tab text |
| `--black` | `#0B0A0A` | Exact Canva swatch: black tab, accent bars, timeline spine/dots, body & heading ink |
| `--gray-raw` | `#D3D2D2` | Exact Canva base swatch (appears lighter on canvas via layer transparency) |
| `--gray-bar` | `#EAE9E9` | Top-left (`56.1%`) and bottom-right (`31.2%`) accent bar segments |
| `--gray-band` | `#F0F0F0` | Soft background band behind `EXPERIENCE` *(swap to `#D3D2D2` for solid unblended look)* |
| `--rule` | `#B8B7B7` | Dot-and-hairline dividers after name and section headings |

## Typography Scale

### Styled (`resume-styled.html`)

| Element | Font Family | Weight | Size | Notes |
| :--- | :--- | :---: | :---: | :--- |
| Name (`h1`) | `Telegraf` | `700`–`800` (`Telegraf-UltraBold.ttf`) | `29.5pt` | Matches Canva `30pt` cap height; `font-synthesis: none` |
| Section Headings (`h2`) | `Telegraf` | `700`–`800` | `11.8pt` | Uppercase, `letter-spacing: 0.01em` |
| Contact Row | `Poppins` | `400` | `7.65pt` | 2 crisp lines (`Location/Phone/Email` + `GitHub/LinkedIn/Portfolio`) preventing crowding |
| Summary Body | `Poppins` | `400` | `7.85pt` | `line-height: 1.4` |
| Role / Org / Project Title / Date | `Poppins` | `700` | `7.75pt` / `7.45pt` | Consistent bold weight (no mixed SemiBold) |
| Bullet Copy | `Poppins` | `400` | `7.5pt` | `line-height: 1.4`, `margin-bottom: 1mm` |
| Skills Rows | `Poppins` | `700` label / `400` values | `7.65pt` | `line-height: 1.42` |
| Education | `Poppins` | `700` degree / `400` school | `7.75pt` / `7.5pt` | No CGPA |

### Plain ATS (`resume-plain-ats.html`)

- Single static font family: **`Lato` (`400`, `700`)** on pure `#FFFFFF` with `#111111` ink.
- Margins: `11mm` top/bottom, `14mm` left/right; `8.5pt` base, `19pt` centered uppercase name, `9.4pt` uppercase headings with `0.8pt` bottom rule.

## A4 Vertical Layout Geometry (Styled)

- **Top bar:** `5.0mm` split (`56.1%` gray / `43.9%` black)
- **Horizontal padding:** `14mm` left and right
- **Section order:** `Header → Summary → Experience (Hero Band + Timeline) → Projects → Skills → Education`
- **Target fill:** `90%–94%` of `841.9pt` A4 height (currently `91.9%` styled, `91.2%` plain)
- **Bottom bar:** `4.4mm` split (`68.8%` black / `31.2%` gray)
