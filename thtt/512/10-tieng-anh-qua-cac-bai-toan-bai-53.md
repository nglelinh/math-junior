---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 53 & Bài dịch số 50"
slug: 10-tieng-anh-qua-cac-bai-toan-bai-53
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 512
month: "02"
year: 2020
magazine_pages: "43"
pages: [45]
lang: vi
permalink: /thtt/512/10-tieng-anh-qua-cac-bai-toan-bai-53/
---

## Bài số 53

**Problem.** *In a probability experiment, we have two events $A$ and $B$ with $P(A) = \dfrac{1}{3}$, with $P(B) = \dfrac{1}{4}$ and $P(A' \cap B') = \dfrac{3}{5}$. Find $P(A \cap B)$.*

*Remark.* $A'$ is the complement of the event $A$.

**Solution.** We have:

$$P(A \cup B) = 1 - P((A \cup B)') = 1 - P(A' \cap B') = 1 - \frac{3}{5} = \frac{2}{5}.$$

Since $P(A \cup B) = P(A) + P(B) - P(A \cap B)$, $P(A \cap B) = P(A) + P(B) - P(A \cup B)$. Therefore:

$$P(A \cap B) = \frac{1}{3} + \frac{1}{4} - \frac{2}{5} = \frac{7}{12} - \frac{2}{5} = \frac{35}{60} - \frac{24}{60} = \frac{11}{60}.$$

### Từ vựng

| Tiếng Anh | Tiếng Việt |
|---|---|
| probability | xác suất |
| experiment | phép thử |
| event | biến cố |
| complement | phần bù, đối |

*(Translated by Nguyễn Phú Hoàng Lan – College of Science, Vietnam National University, Hanoi).*

---

## Bài dịch số 50

**Bài toán.** *Cho điểm $M(1; 2)$ trên mặt phẳng tọa độ. Tìm tọa độ của hai điểm $P$ và $Q$ trên đường tròn $(O, OM)$ ($O$ là gốc tọa độ) sao cho $PQM$ là một tam giác đều.*

**Lời giải.** Ta sẽ sử dụng các tính chất sau đây của số phức để giải bài toán này. Với hai số phức $z$ và $\omega$ ta có:

$$|z\omega| = |z| \cdot |\omega|, \qquad \arg(z \cdot \omega) = \arg(z) + \arg(\omega), \qquad \arg\left(\frac{z}{\omega}\right) = \arg(z) - \arg(\omega) \quad (\omega \ne 0).$$

Giả sử $z$ là số phức biểu diễn bởi điểm $M$: $z = 1 + 2i$. Để sử dụng các tính chất trên, ta cần tìm một số phức $\omega$ có môđun bằng $1$ và argument bằng $\dfrac{2\pi}{3}$ và sau đó điểm tương ứng với $z\omega$ và $\dfrac{z}{\omega}$ sẽ thỏa mãn yêu cầu bài toán. Dễ dàng tính được $\omega = -\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i$. Khi đó:

$$z\omega = (1 + 2i)\left(-\frac{1}{2} + \frac{\sqrt{3}}{2}i\right) = -\frac{1}{2} - \sqrt{3} + \left(-1 + \frac{\sqrt{3}}{2}\right)i$$

và

$$\frac{z}{\omega} = (1 + 2i)\left(-\frac{1}{2} - \frac{\sqrt{3}}{2}i\right) = -\frac{1}{2} + \sqrt{3} + \left(-1 - \frac{\sqrt{3}}{2}\right)i.$$

Do đó $P\left(-\dfrac{1}{2} - \sqrt{3}; -1 + \dfrac{\sqrt{3}}{2}\right)$ và $Q\left(-\dfrac{1}{2} + \sqrt{3}; -1 - \dfrac{\sqrt{3}}{2}\right)$.

*(Nhận xét & tuyên dương bài dịch tốt: Phan Thế Anh – Hà Nam; Nguyễn Thị Mỹ Lệ, Nguyễn Xuân Thành Đạt – Thừa Thiên Huế — Hồ Hải, Hà Nội).*
