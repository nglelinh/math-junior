---
layout: thtt_article
title: "Sai lầm ở đâu? (Số 534)"
slug: sai-lam-o-dau-534
section: "Sai lầm ở đâu?"
author: "KIHIVI, Nguyễn Thanh Giang"
issue: 534
month: 12
year: 2021
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/534/sai-lam-o-dau-534/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/photos/sec-sai-lam.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Tính tổng?

*(Đề đăng trên TH&TT số 530, tháng 8 năm 2021)*

**Phân tích sai lầm.** Lời giải của bạn Hải sai ở bước biến đổi

$$\begin{cases} u_1 q^{19} = 8u_1 q^{16} \\ u_1 + u_1 q^4 = 272 \end{cases} \Leftrightarrow \begin{cases} q^3 = 8 \\ u_1(1 + q^4) = 272. \end{cases}$$

Ta thấy rằng

$$u_1 q^{19} = 8u_1 q^{16} \Leftrightarrow u_1 q^{16}(q^3 - 8) = 0 \Leftrightarrow \left[\begin{array}{l} u_1 = 0 \\ q = 0 \\ q^3 = 8. \end{array}\right.$$

Ngoài ra, trong lời giải của bạn Hải còn một chỗ chưa chính xác, đó là ngay từ đầu bạn đã khẳng định *"Số hạng tổng quát của cấp số nhân là $u_n = u_1 \cdot q^{n-1}, \; \forall n \in \mathbb{N}^*$."* Công thức này đúng với $n \in \mathbb{N}^*, \; n \ge 2$. Chỉ khi nào $q \neq 0$ thì công thức mới đúng với mọi $n \in \mathbb{N}^*$.

**Lời giải đúng.** Gọi $u_1$ và $q$ lần lượt là số hạng đầu tiên và công bội của cấp số nhân $(u_n)$. Số hạng tổng quát của cấp số nhân là $u_n = u_1 \cdot q^{n-1}, \; \forall n \in \mathbb{N}, \; n \ge 2$. Theo giả thiết ta có hệ

$$\begin{cases} u_1 q^{19} = 8u_1 q^{16} \\ u_1 + u_1 q^4 = 272 \end{cases} \Leftrightarrow \begin{cases} u_1 q^{16}(q^3 - 8) = 0 \\ u_1(1 + q^4) = 272. \end{cases}$$

- **TH1:** $\begin{cases} u_1 = 0 \\ u_1(1 + q^4) = 272 \end{cases}$ (vô lí).
- **TH2:** $\begin{cases} q = 0 \\ u_1(1 + q^4) = 272 \end{cases} \Leftrightarrow \begin{cases} q = 0 \\ u_1 = 272. \end{cases}$ Lúc này $u_n = 0, \; \forall n \in \mathbb{N}, \; n \ge 2$, nên không tồn tại tổng $S_{2021} = \dfrac{1}{u_1} + \dfrac{1}{u_2} + \dots + \dfrac{1}{u_{2021}}$.
- **TH3:** $\begin{cases} q^3 - 8 = 0 \\ u_1(1 + q^4) = 272 \end{cases} \Leftrightarrow \begin{cases} q = 2 \\ u_1 = 16. \end{cases}$

Suy ra $u_n = u_1 \cdot q^{n-1} = 16 \cdot 2^{n-1}, \; \forall n \in \mathbb{N}^*$. Do đó:

$$S_{2021} = \frac{1}{16} + \frac{1}{16 \cdot 2^1} + \frac{1}{16 \cdot 2^2} + \dots + \frac{1}{16 \cdot 2^{2020}} = \frac{1}{16}\left(1 + \frac{1}{2^1} + \frac{1}{2^2} + \dots + \frac{1}{2^{2020}}\right).$$

Xét $P = 1 + \dfrac{1}{2^1} + \dfrac{1}{2^2} + \dots + \dfrac{1}{2^{2020}} = \dfrac{1 - \left(\dfrac{1}{2}\right)^{2021}}{1 - \dfrac{1}{2}} = 2 - \dfrac{1}{2^{2020}}$.

Vậy $S_{2021} = \dfrac{1}{16}\left(2 - \dfrac{1}{2^{2020}}\right) = \dfrac{2^{2021} - 1}{2^{2024}}$.

*Nhận xét.* Bạn Trần Thị Thanh Thư (11T1, THPT chuyên Quốc học Huế, Thừa Thiên Huế) đã phát hiện được sai lầm và đưa ra lời giải đúng. Xin hoan nghênh bạn. — *KIHIVI*

## Lời giải đã chuẩn chưa?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/photos/illus-sai-lam-boy.webp' | relative_url }}" alt="Minh họa Sai lầm ở đâu?">
</figure>

**Bài toán.** *Giải bất phương trình $(x - 3)\sqrt{x^2 + 4} \le x^2 - 9$.*

**Một học sinh giải như sau:**

$$(x - 3)\sqrt{x^2 + 4} \le x^2 - 9 \Leftrightarrow (x - 3)\sqrt{x^2 + 4} \le (x - 3)(x + 3) \Leftrightarrow (x - 3)\left(\sqrt{x^2 + 4} - x - 3\right) \le 0 \quad (1).$$

- Nếu $x - 3 \le 0 \Leftrightarrow x \le 3$, ta có: $(1) \Leftrightarrow \sqrt{x^2 + 4} \ge x + 3 \Leftrightarrow \left[\begin{array}{l} x < -3 \\ \begin{cases} x \ge -3 \\ x^2 + 4 \ge x^2 + 6x + 9 \end{cases} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x < -3 \\ -3 \le x \le -\dfrac{5}{6} \end{array}\right. \Leftrightarrow x \le -\dfrac{5}{6}$. Kết hợp với $x \le 3$ ta có $x \le -\dfrac{5}{6}$ là nghiệm BPT.
- Nếu $x - 3 > 0 \Leftrightarrow x > 3$, ta có: $(1) \Leftrightarrow \sqrt{x^2 + 4} \le x + 3 \Leftrightarrow x^2 + 4 \le x^2 + 6x + 9 \Leftrightarrow x \ge -\dfrac{5}{6}$. Kết hợp với $x > 3$ ta có nghiệm của BPT là $x > 3$.

Vậy BPT có tập nghiệm $S = \left(-\infty; -\dfrac{5}{6}\right] \cup (3; +\infty)$.

*Theo bạn lời giải trên đã chuẩn chưa?*

*Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên, Hưng Yên)*

## Phương án chọn có đúng không?

*(Bài bổ sung trong bộ scan số 534)*

Trong đề kiểm tra giữa kỳ I có câu hỏi trắc nghiệm sau:

*Tổng $S$ các nghiệm phương trình $2\cos 3x(2\cos 2x + 1) = 1$ trên đoạn $[-4\pi; 6\pi]$ là*

**A.** $61\pi$ &emsp; **B.** $55\pi$ &emsp; **C.** $50\pi$ &emsp; **D.** $56\pi$.

**Một học sinh đã chọn đáp án A và giải như sau:**

Xét $\sin x = 0 \Leftrightarrow x = m\pi \; (m \in \mathbb{Z})$, thay vào phương trình thấy không thỏa mãn.

Xét $\sin x \neq 0 \Leftrightarrow x \neq m\pi$. Khi đó

$$2\cos 3x(2\cos 2x + 1) = 1 \Leftrightarrow 2[\cos 5x + \cos x] + 2\cos 3x = 1$$

$$\Leftrightarrow 2\sin x\cos 5x + 2\sin x\cos 3x + 2\sin x\cos x = \sin x$$

$$\Leftrightarrow (\sin 6x - \sin 4x) + (\sin 4x - \sin 2x) + \sin 2x = \sin x \Leftrightarrow \sin 6x = \sin x$$

$$\Leftrightarrow \left[\begin{array}{l} x = \dfrac{k2\pi}{5} \\ x = \dfrac{\pi}{7} + \dfrac{l2\pi}{7} \end{array}\right. \quad (k, l \in \mathbb{Z}).$$

Với $x \in [-4\pi; 6\pi]$, khi đó: $-4\pi \le \dfrac{k2\pi}{5} \le 6\pi \Leftrightarrow -10 \le k \le 15$; và $-4\pi \le \dfrac{\pi}{7} + \dfrac{l2\pi}{7} \le 6\pi \Leftrightarrow -\dfrac{29}{2} \le l \le \dfrac{41}{2} \Rightarrow -14 \le l \le 20$.

Do đó tổng nghiệm:

$$S = \sum_{k=-10}^{15} \left(\frac{k2\pi}{5}\right) + \sum_{l=-14}^{20} \left(\frac{\pi}{7} + \frac{l2\pi}{7}\right) = 61\pi.$$

Chọn **A**. *Theo bạn chọn phương án A đã đúng chưa?*

*Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên, Hưng Yên)*
