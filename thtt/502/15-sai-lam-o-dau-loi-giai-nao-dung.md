---
layout: thtt_article
title: "Sai lầm ở đâu? — Điều kiện để phương trình có nghiệm duy nhất! & Lời giải nào đúng?"
slug: "15-sai-lam-o-dau-loi-giai-nao-dung"
section: "Sai lầm ở đâu?"
author: "KIHIVI – Trần Minh Hiền (GV THPT chuyên Quang Trung, Bình Phước)"
issue: 502
month: "04"
year: 2019
magazine_pages: "47"
lang: vi
permalink: /thtt/502/15-sai-lam-o-dau-loi-giai-nao-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Điều kiện để phương trình có nghiệm duy nhất!
*(Đề đăng trên TH&TT số 498, tháng 12 năm 2018)*

**Phân tích sai lầm.** Lời giải của Tú sai ở bước biến đổi:
$$a - 4b = 2\sqrt{2a^2 + b^2} \Leftrightarrow 7a^2 + 8ab - 12b^2 = 0.$$
Ở bước này Tú đã viết là biến đổi tương đương nhưng $a - 4b$ có thể âm nên biến đổi không tương đương (chỉ là biến đổi hệ quả).

**Lời giải đúng.** Điều kiện: $x \ge -3$ $(*)$. Đặt $a = 2x - 1$, $b = \sqrt{x + 3}$ ($b \ge 0$). Khi đó $8x^2 - 7x + 5 = 2a^2 + b^2$, phương trình $(1)$ trở thành:
$$a - 4b = 2\sqrt{2a^2 + b^2} \Leftrightarrow \begin{cases} a - 4b \ge 0 \\ (a - 4b)^2 = 4(2a^2 + b^2) \end{cases} \Leftrightarrow \begin{cases} a \ge 4b \\ (7a - 6b)(a + 2b) = 0. \end{cases}$$

- Trường hợp $\begin{cases} a \ge 4b \\ 7a = 6b \end{cases} \Rightarrow 6b \ge 28b \Rightarrow b \le 0$. Kết hợp $b \ge 0$ suy ra $a = b = 0 \Rightarrow \begin{cases} 2x - 1 = 0 \\ \sqrt{x + 3} = 0 \end{cases}$ (vô nghiệm).
- Trường hợp $\begin{cases} a \ge 4b \\ a = -2b \end{cases} \Rightarrow b \le 0$. Kết hợp $b \ge 0$ suy ra $a = b = 0$ (vô nghiệm).

**Kết luận:** Phương trình đã cho vô nghiệm.

*Nhận xét:* Các bạn phát hiện sai lầm và giải đúng gồm học sinh đến từ Phú Thọ và Nghệ An. — *KIHIVI*

---

## Lời giải nào đúng?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/photos/ill-loi-giai-nao-dung.webp' | relative_url }}" alt="Minh họa Lời giải nào đúng?">
</figure>

Trong tiết ôn tập chuẩn bị cho kỳ thi THPT Quốc gia năm 2019, thầy giáo ra đề toán:

> *Cho số phức $z$ thỏa mãn $z + \bar{z} = 4$ và $2z + \bar{z} = (1 + i)|z|$. Hỏi $|z|$ bằng bao nhiêu?*

Hai bạn học sinh trình bày hai lời giải khác nhau:

- **Lời giải 1.** Lấy phương trình thứ hai trừ đi phương trình thứ nhất được $z = (|z| - 4) + i|z|$. Lấy môđun hai vế:
$$|z| = \sqrt{(|z| - 4)^2 + |z|^2} \Rightarrow |z|^2 = (|z| - 4)^2 + |z|^2 \Rightarrow (|z| - 4)^2 = 0 \Rightarrow |z| = 4.$$
- **Lời giải 2.** Đặt $z = a + ib$ ($a, b \in \mathbb{R}$). Từ $z + \bar{z} = 2a = 4 \Rightarrow a = 2$. Mặt khác $a + ib = (|z| - 4) + i|z|$, so sánh phần thực suy ra $|z| - 4 = a = 2 \Rightarrow |z| = 6$.

Cả hai lời giải đều có vẻ hợp lí nhưng lại cho hai đáp số khác nhau. *Ý kiến của bạn về hai lời giải trên và lời giải đúng là gì?*

*TRẦN MINH HIỀN (GV THPT chuyên Quang Trung, Bình Phước)*
