---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 40 & Bài dịch số 37"
slug: 12-tieng-anh-qua-cac-bai-toan-bai-so-40
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 499
month: "01"
year: 2019
magazine_pages: "43"
pages: [58]
lang: vi
permalink: /thtt/499/12-tieng-anh-qua-cac-bai-toan-bai-so-40/
---

### BÀI SỐ 40

**Problem.** *In a probability experiment, we have two events $A$ and $B$ with $P(A) = \dfrac{1}{3}$, $P(B) = \dfrac{1}{4}$, and $P(A' \cap B') = \dfrac{3}{5}$. Find $P(A \cap B)$.*

**Solution.** We have

$$P(A \cup B) = 1 - P\big[(A \cup B)'\big] = 1 - P(A' \cap B') = 1 - \frac{3}{5} = \frac{2}{5}.$$

Since $P(A \cup B) = P(A) + P(B) - P(A \cap B)$,

$$P(A \cap B) = P(A) + P(B) - P(A \cup B).$$

Therefore $P(A \cap B) = \dfrac{1}{3} + \dfrac{1}{4} - \dfrac{2}{5} = \dfrac{7}{12} - \dfrac{2}{5} = \dfrac{11}{60}$.

**Remark.** $A'$ is the complement of the event $A$.

#### Từ vựng

| Tiếng Anh | Tiếng Việt |
| :--- | :--- |
| *Probability* | xác suất |
| *Experiment* | phép thử |
| *Event* | biến cố |
| *Complement* | phần bù, đối |

*Translated by NGUYEN PHU HOANG LAN (College of Science – Vietnam National University, Hanoi)*

### BÀI DỊCH SỐ 37

**Bài toán.** *Tính $\lim \left(\dfrac{1}{2} + \dfrac{2}{4} + \dfrac{3}{8} + \dots + \dfrac{n}{2^n}\right)$.*

**Lời giải.** Ta có $\dfrac{n}{2^n} = \dfrac{n+1}{2^{n-1}} - \dfrac{n+2}{2^n}$. Vì vậy

$$\frac{1}{2} + \frac{2}{4} + \dots + \frac{n}{2^n} = \left(\frac{2}{2^0} - \frac{3}{2^1}\right) + \left(\frac{3}{2^1} - \frac{4}{2^2}\right) + \dots + \left(\frac{n+1}{2^{n-1}} - \frac{n+2}{2^n}\right) = \frac{2}{2^0} - \frac{n+2}{2^n}.$$

Do đó $\lim\left(\dfrac{1}{2} + \dfrac{2}{4} + \dfrac{3}{8} + \dots + \dfrac{n}{2^n}\right) = \lim\left(\dfrac{2}{2^0} - \dfrac{n+2}{2^n}\right) = 2$. $\square$

*Nhận xét.* Các bạn có bài dịch tốt, gửi bài về Tòa soạn sớm: Thừa Thiên Huế (*Huỳnh Lê Phương Hằng, Nguyễn Nhật Minh*, 11 Toán 1, THPT chuyên Quốc học Huế); Bến Tre (*Lê Ngô Nhật Huy*, 12A1, THPT Lạc Long Quân, TP. Bến Tre). — *Hồ Hải (Hà Nội)*
