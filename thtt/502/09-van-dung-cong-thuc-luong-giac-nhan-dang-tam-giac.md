---
layout: thtt_article
title: "Vận dụng công thức lượng giác và các hệ thức lượng trong tam giác để nhận dạng tam giác"
slug: "09-van-dung-cong-thuc-luong-giac-nhan-dang-tam-giac"
section: "Diễn đàn Dạy học toán"
author: "Bùi Trung Hiếu (GV THPT Hưng Đạo, Tứ Kỳ, Hải Dương)"
issue: 502
month: "04"
year: 2019
magazine_pages: "28–32"
lang: vi
permalink: /thtt/502/09-van-dung-cong-thuc-luong-giac-nhan-dang-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/photos/sec-dien-dan-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học toán">
</figure>

Đối với các trường phổ thông, dạy toán là dạy hoạt động toán học. Thông qua quá trình hướng dẫn học sinh giải toán theo bốn bước của G. Polya, giáo viên giúp học sinh rèn luyện các hoạt động trí tuệ khái quát hóa, tương tự hóa, đặc biệt hóa, hệ thống hóa, so sánh... từ đó nhận dạng các tam giác dựa trên việc vận dụng công thức lượng giác và các hệ thức trong tam giác.

**Dạng đề:** *"Cho tam giác $ABC$ thỏa mãn một điều kiện cho trước, chứng minh rằng $ABC$ là tam giác cân, vuông, đều."*

**Phương pháp chung:** Sử dụng các phép biến đổi tương đương hoặc hệ quả, hoặc sử dụng bất đẳng thức tam giác ($A \ge B$ hoặc $A \le B$) rồi xét điều kiện xảy ra dấu đẳng thức.

---

## I. Đẳng thức trong tam giác

**Bài toán xuất phát.** *Chứng minh rằng trong tam giác $ABC$ bất kỳ ta có hệ thức:*
$$\sin A + \sin B + \sin C = 4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}. \quad (1.1)$$

*Lời giải.* Vì $\frac{A + B + C}{2} = \frac{\pi}{2}$ nên $\sin\frac{A + B}{2} = \cos\frac{C}{2}$, $\cos\frac{A + B}{2} = \sin\frac{C}{2}$. Ta có:
$$\sin A + \sin B + \sin C = 2\sin\frac{A + B}{2}\cos\frac{A - B}{2} + 2\sin\frac{C}{2}\cos\frac{C}{2} = 2\cos\frac{C}{2}\left(\cos\frac{A - B}{2} + \cos\frac{A + B}{2}\right) = 4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}.$$

**Bài tập tương tự** (trong tam giác $ABC$ bất kỳ):
$$\begin{aligned}
\sin 2A + \sin 2B + \sin 2C &= 4\sin A\sin B\sin C \quad (2.1) \\
\sin 3A + \sin 3B + \sin 3C &= -4\cos\frac{3A}{2}\cos\frac{3B}{2}\cos\frac{3C}{2} \quad (1.2) \\
\sin 4A + \sin 4B + \sin 4C &= -4\sin 2A\sin 2B\sin 2C \quad (2.2) \\
\cos A + \cos B + \cos C &= 1 + 4\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \quad (3.1) \\
\cos 2A + \cos 2B + \cos 2C &= -1 - 4\cos A\cos B\cos C \quad (4.1) \\
\cos 3A + \cos 3B + \cos 3C &= 1 - 4\sin\frac{3A}{2}\sin\frac{3B}{2}\sin\frac{3C}{2} \quad (3.2) \\
\cos 4A + \cos 4B + \cos 4C &= -1 + 4\cos 2A\cos 2B\cos 2C \quad (4.2) \\
\tan A + \tan B + \tan C &= \tan A\tan B\tan C \quad (5.1) \\
\tan 2A + \tan 2B + \tan 2C &= \tan 2A\tan 2B\tan 2C. \quad (5.2)
\end{aligned}$$

**Khái quát hóa:**
- $\sin(2k + 1)A + \sin(2k + 1)B + \sin(2k + 1)C = (-1)^k 4\cos(2k + 1)\frac{A}{2}\cos(2k + 1)\frac{B}{2}\cos(2k + 1)\frac{C}{2}$ $(1a)$
- $\sin 2kA + \sin 2kB + \sin 2kC = (-1)^{k+1} 4\sin kA\sin kB\sin kC$ $(2a)$
- $\cos(2k + 1)A + \cos(2k + 1)B + \cos(2k + 1)C = 1 + (-1)^k 4\sin(2k + 1)\frac{A}{2}\sin(2k + 1)\frac{B}{2}\sin(2k + 1)\frac{C}{2}$ $(3a)$
- $\cos 2kA + \cos 2kB + \cos 2kC = -1 + (-1)^k 4\cos kA\cos kB\cos kC$ $(4a)$
- $\tan kA + \tan kB + \tan kC = \tan kA\tan kB\tan kC$. $(5a)$

---

## II. Bất đẳng thức trong tam giác

**Bài toán xuất phát.** *Chứng minh rằng trong tam giác $ABC$ bất kỳ ta luôn có:*
$$\sin A + \sin B + \sin C \le \frac{3\sqrt{3}}{2}. \quad (6)$$

- **Lời giải 1.** Chứng minh kết quả tổng quát với $0 < x, y, z < \pi$: $\dfrac{\sin x + \sin y + \sin z}{3} \le \sin\dfrac{x + y + z}{3}$ bằng kỹ thuật quy nạp Cauchy lùi (dùng $\frac{\sin x + \sin y}{2} \le \sin\frac{x + y}{2}$). Thay $x = A, y = B, z = C$ suy ra $\sin A + \sin B + \sin C \le 3\sin\frac{\pi}{3} = \frac{3\sqrt{3}}{2}$. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.
- **Lời giải 2.** Xét $\sin A + \sin B + \sin C + \sin\frac{\pi}{3} = 2\sin\frac{A + B}{2}\cos\frac{A - B}{2} + 2\sin\left(\frac{C}{2} + \frac{\pi}{6}\right)\cos\left(\frac{C}{2} - \frac{\pi}{6}\right) \le 4\sin\frac{\pi}{3}$, suy ra $\sin A + \sin B + \sin C \le 3\sin\frac{\pi}{3} = \frac{3\sqrt{3}}{2}$.

**Khai thác và khái quát hóa:**
- Bằng nguyên lý đối ngẫu (góc chia đôi, hàm đổi chéo):
$$\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} \le \frac{3\sqrt{3}}{2}. \quad (6.1)$$
- $\sin\dfrac{mA + nB}{m + n} + \sin\dfrac{mB + nC}{m + n} + \sin\dfrac{mC + nA}{m + n} \le \dfrac{3\sqrt{3}}{2}$. $(6.2)$
- $\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2} \le \dfrac{3\sqrt{3}}{8}$ $(6.3)$ và $\sin A\sin B\sin C \le \dfrac{3\sqrt{3}}{8}$. $(6.3')$
- Với mọi $x, y, z > 0$:
$$\cos^x\frac{A}{2}\cos^y\frac{B}{2}\cos^z\frac{C}{2} \le \left(\frac{3\sqrt{3}}{2(x + y + z)}\right)^{x + y + z} x^x y^y z^z. \quad (6.4)$$
$$\sin^x A\sin^y B\sin^z C \le \left(\frac{3\sqrt{3}}{2(x + y + z)}\right)^{x + y + z} x^x y^y z^z. \quad (6.4')$$
- Đặc biệt hóa: $\sin^2 A\sin^2 B\sin^2 C \le \frac{27}{64}$ $(6.5)$; $\frac{1}{\sin^2 A} + \frac{1}{\sin^2 B} + \frac{1}{\sin^2 C} \ge 4$ $(6.6)$; $\cot^{2n} A + \cot^{2n} B + \cot^{2n} C \ge \frac{1}{3^{n-1}}$ $(6.7)$; $\tan^2\frac{A}{2} + \tan^2\frac{B}{2} + \tan^2\frac{C}{2} \ge 1$ $(6.7')$.
- Từ định lí sin: $a + b + c \le 3\sqrt{3}\,R$ $(6.8)$ và $S = pr \le \dfrac{3\sqrt{3}}{2}Rr$ $(6.9)$.

---

## III. Nhận dạng tam giác

**Thí dụ 1.** *Chứng minh rằng điều kiện cần và đủ để tam giác $ABC$ vuông tại $A$ là $m_b^2 + m_c^2 = 5m_a^2$.*

*Lời giải.* Áp dụng công thức trung tuyến $m_a^2 = \frac{b^2 + c^2}{2} - \frac{a^2}{4}$, $m_b^2 = \frac{c^2 + a^2}{2} - \frac{b^2}{4}$, $m_c^2 = \frac{a^2 + b^2}{2} - \frac{c^2}{4}$. Khi đó:
$$m_b^2 + m_c^2 = 5m_a^2 \Leftrightarrow \frac{a^2 + c^2}{2} - \frac{b^2}{4} + \frac{b^2 + a^2}{2} - \frac{c^2}{4} = 5\left(\frac{b^2 + c^2}{2} - \frac{a^2}{4}\right) \Leftrightarrow b^2 + c^2 = a^2 \Leftrightarrow \triangle ABC \text{ vuông tại } A.$$
*(Chú ý: cần dùng dấu tương đương $\Leftrightarrow$ để đảm bảo đủ cả điều kiện cần và điều kiện đủ.)*

**Thí dụ 2.** *Chứng minh rằng điều kiện cần và đủ để tam giác $ABC$ vuông là $\cos 2A + \cos 2B + \cos 2C = -1$. $(7)$*

*Lời giải.* Từ công thức $(4.1)$:
$$(7) \Leftrightarrow -1 - 4\cos A\cos B\cos C = -1 \Leftrightarrow \cos A\cos B\cos C = 0 \Leftrightarrow \left[\begin{aligned} &\cos A = 0 \\ &\cos B = 0 \\ &\cos C = 0 \end{aligned}\right. \Leftrightarrow \triangle ABC \text{ vuông}.$$
Tương tự từ $(5.2)$: $\triangle ABC$ vuông $\Leftrightarrow \tan 2A + \tan 2B + \tan 2C = 0$.

**Thí dụ 3.** *Chứng minh rằng tam giác $ABC$ cân hoặc vuông nếu $\dfrac{\sin^2 B}{\sin^2 C} = \dfrac{\tan B}{\tan C}$.*

*Lời giải.* Ta có:
$$\frac{\sin^2 B}{\sin^2 C} = \frac{\tan B}{\tan C} \Leftrightarrow \sin B\cos B = \sin C\cos C \Leftrightarrow \sin 2B = \sin 2C \Leftrightarrow \left[\begin{aligned} &2B = 2C \\ &2B = \pi - 2C \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &B = C \\ &A = \frac{\pi}{2}. \end{aligned}\right.$$
Vậy tam giác $ABC$ cân tại $A$ hoặc vuông tại $A$.

**Thí dụ 4.** *Chứng minh rằng tam giác $ABC$ vuông tại $A$ nếu $\dfrac{b}{\cos B} + \dfrac{c}{\cos C} = \dfrac{a}{\sin B\sin C}$.*

*Lời giải.* Theo định lý sin:
$$\frac{\sin B}{\cos B} + \frac{\sin C}{\cos C} = \frac{\sin A}{\sin B\sin C} \Leftrightarrow \frac{\sin(B + C)}{\cos B\cos C} = \frac{\sin A}{\sin B\sin C} \Leftrightarrow \cos B\cos C = \sin B\sin C \Leftrightarrow \cos(B + C) = 0 \Leftrightarrow B + C = \frac{\pi}{2}.$$
Vậy tam giác $ABC$ vuông tại $A$.

Tương tự, nếu thay dấu bất đẳng thức trong các hệ thức $(6)$ đến $(6.8)$ bởi dấu "$=$", ta thu được một loạt các điều kiện cần và đủ để tam giác $ABC$ đều.
