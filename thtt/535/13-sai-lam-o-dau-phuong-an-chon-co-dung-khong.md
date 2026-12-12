---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 530 (Tính tổng?) & Phương án chọn có đúng không?"
slug: "13-sai-lam-o-dau-phuong-an-chon-co-dung-khong"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Thanh Giang"
issue: 535
month: 1
year: 2022
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/535/13-sai-lam-o-dau-phuong-an-chon-co-dung-khong/
---

<figure class="thtt-fig thtt-sec">
  <img src="{{ '/public/thtt/535/photos/sec-sai-lam.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Tính tổng?

*(Đề đăng trên TH&TT số 530, tháng 8 năm 2021)*

**Phân tích sai lầm.** Lời giải có thiếu sót khi xét trường hợp $m \ne 1$ do đó làm thiếu giá trị của $m$ để hệ có nghiệm duy nhất. Hệ có nghiệm duy nhất khi $(2)$ có nghiệm kép $x \ne -1$ hoặc $(2)$ có hai nghiệm phân biệt trong đó có một nghiệm $x = -1$.

**Lời giải đúng trường hợp $m \ne 1$ như sau:**

Với $m \ne 1$, phương trình $(2)$ là phương trình bậc hai. Hệ có nghiệm duy nhất khi $(2)$ có nghiệm kép $x \ne -1$ hoặc $(2)$ có hai nghiệm phân biệt trong đó có một nghiệm $x = -1$. Điều đó xảy ra khi:
$$\left[\begin{array}{l} \begin{cases} \Delta = -4m^2 + 5 = 0 \\ -\dfrac{2m - 1}{2(m - 1)} \ne -1 \end{cases} \\ \begin{cases} \Delta = -4m^2 + 5 > 0 \\ (m - 1) + (2m - 1)(-1) + 2m + 1 = 0 \end{cases} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \begin{cases} m = \pm\dfrac{\sqrt{5}}{2} \\ -1 \ne -2 \end{cases} \\ \begin{cases} -\dfrac{\sqrt{5}}{2} < m < \dfrac{\sqrt{5}}{2} \\ m = -1 \end{cases} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} m = \pm\dfrac{\sqrt{5}}{2} \\ m = -1 \end{array}\right..$$

Vậy hệ có nghiệm duy nhất khi $m = \pm 1;\, m = \pm\dfrac{\sqrt{5}}{2}$.

*Nhận xét.* Bạn Trần Thị Thanh Thư, 11T1, THPT chuyên Quốc học Huế, Thừa Thiên Huế đã phát hiện được sai lầm và đưa ra lời giải đúng. Xin hoan nghênh bạn.

*KIHIVI*

## Phương án chọn có đúng không?

Trong đề kiểm tra giữa kỳ I có câu hỏi trắc nghiệm sau:

*Tổng $S$ các nghiệm phương trình $2\cos 3x(2\cos 2x + 1) = 1$ trên đoạn $[-4\pi; 6\pi]$ là:*

**A.** $61\pi$ &emsp; **B.** $55\pi$ &emsp; **C.** $50\pi$ &emsp; **D.** $56\pi$.

*Một học sinh đã chọn đáp án A và giải như sau:*

Xét $\sin x = 0 \Leftrightarrow x = m\pi\ (m \in \mathbb{Z})$ thay vào phương trình thấy không thỏa mãn.

Xét $\sin x \ne 0 \Leftrightarrow x \ne m\pi$. Khi đó:
$$2\cos 3x(2\cos 2x + 1) = 1 \Leftrightarrow 2[\cos 5x + \cos x] + 2\cos 3x = 1$$
$$\Leftrightarrow 2\sin x\cos 5x + 2\sin x\cos 3x + 2\sin x\cos x = \sin x \Leftrightarrow (\sin 6x - \sin 4x) + (\sin 4x - \sin 2x) + \sin 2x = \sin x$$
$$\Leftrightarrow \sin 6x = \sin x \Leftrightarrow \left[\begin{array}{l} x = \dfrac{k2\pi}{5} \\ x = \dfrac{\pi}{7} + \dfrac{l2\pi}{7} \end{array}\right. \quad (k, l \in \mathbb{Z}).$$

Với $x \in [-4\pi; 6\pi]$, khi đó:
$$-4\pi \le \frac{k2\pi}{5} \le 6\pi \Leftrightarrow -10 \le k \le 15;$$
$$-4\pi \le \frac{\pi}{7} + \frac{l2\pi}{7} \le 6\pi \Leftrightarrow \frac{-29}{2} \le l \le \frac{41}{2} \Rightarrow -14 \le l \le 20.$$

Do đó tổng nghiệm:
$$S = \sum_{k = -10}^{15} \left(\frac{k2\pi}{5}\right) + \sum_{l = -14}^{20} \left(\frac{\pi}{7} + \frac{l2\pi}{7}\right) = 61\pi.$$

Chọn A.

*Theo bạn chọn phương án A đã đúng chưa?*

*Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên, Hưng Yên)*
