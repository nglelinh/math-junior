---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 278)"
slug: "10-giai-bai-ky-truoc-278"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 282
month: "12"
year: 2000
magazine_pages: "14–20"
pages: "14–20"
lang: vi
permalink: /thtt/282/10-giai-bai-ky-truoc-278/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/282/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/278

*Viết tổng $\dfrac{2}{1} + \dfrac{2^2}{2} + \dfrac{2^3}{3} + \dots + \dfrac{2^n}{n}$ thành phân số tối giản $\dfrac{p}{s}$. Chứng minh rằng $p$ chia hết cho $8$ với mọi $n > 3$.*

**Lời giải.** Trong đề bài toán đã thay điều kiện $n \ge 3$ bởi $n > 3$, vì với $n = 3$ ta có $\dfrac{p}{s} = \dfrac{20}{3}$ mà $20$ không chia hết cho $8$.

*Nhận xét.* Nếu phân số tối giản $\dfrac{a}{b}$ là tổng của những phân số tối giản mà tử số của mỗi phân số đó chia hết cho $2^k$ thì $a$ cũng chia hết cho $2^k$ (1).

Thật vậy do $2^k$ và mẫu số của các phân số tối giản là nguyên tố cùng nhau nên $2^k$ và mẫu số chung $b$ của chúng cũng nguyên tố cùng nhau, lấy $2^k$ làm thừa số chung, suy ra $a$ chia hết cho $2^k$.

- Với $n = 4$ ta có $\dfrac{p}{s} = \dfrac{2}{1} + \dfrac{2^2}{2} + \dfrac{2^3}{3} + \dfrac{2^4}{4} = \dfrac{32}{3} \implies p \vdots 8$.
- Với $n = 5$ ta có $\dfrac{p}{s} = \dfrac{2}{1} + \dfrac{2^2}{2} + \dfrac{2^3}{3} + \dfrac{2^4}{4} + \dfrac{2^5}{5} = \dfrac{256}{15} \implies p \vdots 8$.
- Với $n \ge 6$ ta có $\dfrac{p}{s} = \dfrac{256}{15} + \dfrac{2^6}{6} + \dfrac{2^7}{7} + \dots + \dfrac{2^n}{n}$. Đặt $\dfrac{2^6}{6} + \dfrac{2^7}{7} + \dots + \dfrac{2^n}{n} = \dfrac{x}{y}$ ($x, y \in \mathbb{N}$, $(x, y) = 1$).

Các phân số $\dfrac{2^6}{6}, \dfrac{2^7}{7}, \dots, \dfrac{2^n}{n}$ đều có dạng $\dfrac{2^m}{m} = \dfrac{2^3 \cdot 2^{m-3}}{m}$. Với $m \ge 6$, $m \in \mathbb{N}$ dễ dàng chứng minh bằng quy nạp rằng $2^{m-3} > m$ nên phân số $\dfrac{2^m}{m}$ sau khi rút gọn thành phân số tối giản thì tử số của phân số tối giản ấy cũng chia hết cho $2^3$. Áp dụng nhận xét (1) ta có $x \vdots 2^3$.

Lại áp dụng nhận xét (1) với $\dfrac{p}{s} = \dfrac{256}{15} + \dfrac{x}{y}$ ta có $p$ chia hết cho $8$ với mọi $n \ge 4$.

**Nhận xét.** Tất cả các lời giải tốt đều đưa ra đính chính cho đề bài là $n \ge 4$ chứ không phải $n \ge 3$. Các bạn có lời giải tốt từ Nam Định, Bắc Ninh, Hòa Bình, Vĩnh Phúc, Hải Dương, Thanh Hóa, Nghệ An, Kon Tum, Khánh Hòa, Tp Hồ Chí Minh.

*TỐ NGUYÊN*

---

## Bài T2/278

*Cho các số không âm $a, b, c, d$ thỏa mãn $a + b + c = d$ và $d \le 1$. Chứng minh rằng mỗi tổng $a + b$, $b + c$, $c + d$ đều không nhỏ hơn $16abcd$.*

**Lời giải.** Ta có:
$$1 \ge d^2 = [(a + b) + c]^2 \ge 4(a + b)c \implies a + b \ge 4(a + b)^2 c \ge 4 \cdot 4abc \ge 16abcd \quad (\text{vì } 0 \le d \le 1).$$
Đẳng thức xảy ra:
$$\iff \begin{cases} \left[\begin{array}{l} a + b = 0 \\ a + b = c \end{array}\right. \\ a = b \\ abc = abcd \end{cases} \iff \left[\begin{array}{l} a = b = 0;\; d = c \\ \begin{cases} a = b = 1/4 \\ c = 1/2 \\ d = 1. \end{cases} \end{array}\right.$$
Hoàn toàn tương tự ta có $b + c \ge 16abcd$.

Vì $d = a + b + c \implies d \ge b \implies d + c \ge b + c \ge 16abcd$.

*Lưu ý:* $d + c = 16abcd \iff a = b = c = d = 0$.

**Nhận xét.** Nhiều bạn làm quá phức tạp và quên trường hợp $a = b = 0$; $d = c$. Các bạn có lời giải đầy đủ và ngắn gọn từ Hà Nội, Hòa Bình, Khánh Hòa, Hải Dương, Nghệ An, Hà Tĩnh, Yên Bái, Vĩnh Phúc, Hà Tây, Phú Thọ.

*LÊ THỐNG NHẤT*

---

## Bài T3/278

*Cho các số thực dương $x_1, x_2, \dots, x_n$ với $n \ge 3$. Chứng minh rằng:*
$$\frac{x_1^2 + x_2 x_3}{x_1(x_2 + x_3)} + \frac{x_2^2 + x_3 x_4}{x_2(x_3 + x_4)} + \dots + \frac{x_{n-1}^2 + x_n x_1}{x_{n-1}(x_n + x_1)} + \frac{x_n^2 + x_1 x_2}{x_n(x_1 + x_2)} \ge n.$$

**Lời giải** *(của Nguyễn Đăng Hợp, 9A2, THCS Lê Quý Đôn, Ý Yên, Nam Định)*. Đặt $A$ là vế trái, ta có:
$$\begin{aligned}
A + n &= \left(\frac{x_1^2 + x_2 x_3}{x_1(x_2 + x_3)} + 1\right) + \left(\frac{x_2^2 + x_3 x_4}{x_2(x_3 + x_4)} + 1\right) + \dots + \left(\frac{x_{n-1}^2 + x_n x_1}{x_{n-1}(x_n + x_1)} + 1\right) + \left(\frac{x_n^2 + x_1 x_2}{x_n(x_1 + x_2)} + 1\right) \\
&= \frac{(x_1 + x_2)(x_1 + x_3)}{x_1(x_2 + x_3)} + \frac{(x_2 + x_3)(x_2 + x_4)}{x_2(x_3 + x_4)} + \dots + \frac{(x_{n-1} + x_n)(x_{n-1} + x_1)}{x_{n-1}(x_n + x_1)} + \frac{(x_n + x_1)(x_n + x_2)}{x_n(x_1 + x_2)}.
\end{aligned}$$
Mỗi số hạng trong tổng trên đều dương. Do đó ta có thể áp dụng bất đẳng thức Côsi cho $n$ số hạng ấy; sau đó rút gọn thì được:
$$A + n \ge n\sqrt[n]{\frac{(x_1 + x_3)(x_2 + x_4)\dots(x_{n-1} + x_1)(x_n + x_2)}{x_1 x_2 \dots x_{n-1} x_n}} \qquad (1)$$
Mặt khác ta có:
$$(x_1 + x_3)(x_2 + x_4)\dots(x_{n-1} + x_1)(x_n + x_2) \ge 2\sqrt{x_1 x_3} \cdot 2\sqrt{x_2 x_4} \dots 2\sqrt{x_{n-1} x_1} \cdot 2\sqrt{x_n x_2} = 2^n x_1 x_2 \dots x_n \qquad (2)$$
Từ (1) và (2), suy ra: $A + n \ge 2n \iff A \ge n$.

**Nhận xét.**
1. Trong số gần 70 bài giải gửi đến tòa soạn, có 52 bài giải đúng. Hầu hết các bài giải chưa đúng đều mắc sai lầm cho rằng các số $x_1, x_2, \dots, x_n$ có vai trò như nhau nên đã cho thêm giả thiết $x_1 \le x_2 \le \dots \le x_n$ (không đúng vì vế trái chỉ bất biến theo phép hoán vị vòng quanh chứ không đối xứng hoàn toàn).
2. Điều kiện cần và đủ để xảy ra đẳng thức là: khi $n$ chẵn: $x_1 = x_3 = \dots = x_{n-1}$ và $x_2 = x_4 = \dots = x_n$; khi $n$ lẻ: $x_1 = x_2 = \dots = x_n$.
3. Các bạn có lời giải tốt từ Vĩnh Phúc, Phú Thọ, Hà Nội, Hải Dương, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Khánh Hòa, Tp Hồ Chí Minh.

*NGUYỄN HUY ĐOAN*

---

## Bài T4/278

*Hai tam giác đồng dạng $ABC$ và $A_1 B_1 C_1$ thỏa mãn điều kiện: điểm $A_1$ nằm trên tia $CB$, điểm $B_1$ nằm trên tia $AC$, điểm $C_1$ nằm trên tia $BA$. Chứng minh rằng trực tâm của $\triangle A_1 B_1 C_1$ trùng với tâm đường tròn ngoại tiếp $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/282/figures/fig-t4-278.svg' | relative_url }}" alt="Hình vẽ Bài T4/278">
</figure>

**Lời giải.** Xét tam giác nhọn $ABC$ và $A_1, B_1, C_1$ thuộc $3$ cạnh tam giác. Gọi $O$ là trực tâm $\triangle A_1 B_1 C_1$. Từ $C_1 K$ và $B_1 H$ là đường cao $\triangle A_1 B_1 C_1$ suy ra tứ giác $A_1 HOK$ nội tiếp.

Từ đó suy ra:
$$\widehat{B_1 O C_1} = \widehat{HOK} = 180^\circ - \widehat{A_1} = 180^\circ - \widehat{A}.$$
Do đó tứ giác $B_1 O C_1 A$ nội tiếp. Nên:
$$\widehat{OAC} = \widehat{OC_1 B_1} = 90^\circ - \widehat{C_1 B_1 A_1} = 90^\circ - \widehat{B}.$$
Tương tự $\widehat{OCA} = 90^\circ - \widehat{B}$ tức là $\triangle OAC$ cân, suy ra $OA = OC$. Chứng minh tương tự được $OC = OB$. Vậy $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$. Các trường hợp khác chứng minh tương tự.

**Nhận xét.** Các bạn giải tốt bài này từ Yên Bái, Bắc Ninh, Hà Tây, Hải Dương, Hà Nội, Nam Định, Khánh Hòa, Tp Hồ Chí Minh.

*VŨ KIM THỦY*

---

## Bài T5/278

*Ở $6$ đỉnh của một hình lục giác lồi có ghi $6$ số chẵn liên tiếp theo chiều kim đồng hồ. Ta thay đổi các số như sau: mỗi lần chọn một cạnh bất kì rồi cộng mỗi số ở hai đỉnh thuộc cạnh đó với cùng một số nguyên nào đó. Hỏi sau một số lần thay đổi như thế nào thì $6$ số mới ở các đỉnh lục giác có thể bằng nhau không?*

**Lời giải** *(của bạn Vũ Minh Triều, 8A, THCS Hồ Xuân Hương, Quỳnh Lưu, Nghệ An)*. Gọi các số chẵn ghi ở $6$ đỉnh của lục giác lúc đầu theo thứ tự từ nhỏ đến lớn là $a_1, a_2, a_3, a_4, a_5, a_6$. Ta có:
$$(a_2 + a_4 + a_6) - (a_1 + a_3 + a_5) = 6.$$
Mỗi lần thay đổi thì hai số kề nhau (theo thứ tự trên, coi $a_6$ kề với $a_1$) đều cộng thêm cùng một số nên hiệu của hai tổng trên không đổi và luôn bằng $6$. Nếu $6$ số mới ở các đỉnh lục giác đều bằng nhau thì hiệu trên bằng $0$, nên điều này không thể xảy ra.

**Nhận xét.** Nhiều bạn làm dài hơn khi thay các số $a_i$ bằng các số chẵn liên tiếp rồi tính toán để dẫn đến mâu thuẫn. Đông đảo các bạn từ Phú Thọ, Hà Nội, Hà Tây, Hòa Bình, Hải Phòng, Bắc Ninh, Nam Định, Ninh Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Đắk Lắk, Khánh Hòa, Tp Hồ Chí Minh có lời giải đúng.

*VIỆT HẢI*

---

## Bài T6/278

*Dãy số $(u_n)$ ($n = 0, 1, 2, \dots$) được xác định bởi $u_0 = 0$, $u_1 = 1$, $u_{n+2} = 1999u_{n+1} - u_n$. Tìm tất cả số tự nhiên $n$ sao cho $u_n$ là số nguyên tố.*

**Lời giải** *(của bạn Nguyễn Thanh Mai, 11A1, THPT chuyên Vĩnh Phúc)*. Trước hết bằng quy nạp ta dễ chứng minh được: $u_n \in \mathbb{N}^*$ và $u_{n+1} \ge 1998u_n$ với mọi $n \ge 1$.

Tiếp theo ta có:
$$1999 = \frac{u_{n+2} + u_n}{u_{n+1}} = \frac{u_{n+1} + u_{n-1}}{u_n} \implies u_{n+2} u_n - u_{n+1}^2 = \text{hằng số} = u_0 u_2 - u_1^2 = -1.$$
Vậy:
$$u_n u_{n+2} = (u_{n+1} - 1)(u_{n+1} + 1) \qquad (1)$$
Với $n \le 2$ thì $u_2 = 1999$ là số nguyên tố.

Ta chứng minh với $n \ge 3$ thì không tồn tại $n$ để $u_n$ là số nguyên tố: Thật vậy giả sử $u_n$ là số nguyên tố với $n \ge 3$. Từ (1) ta có $u_n u_{n-2} = (u_{n-1} - 1)(u_{n-1} + 1) \implies (u_{n-1} - 1)(u_{n-1} + 1) \vdots u_n$.

Vì $u_{n-1} + 1 < 1998 u_{n-1} < u_n$ nên $(u_{n-1} - 1) \vdots u_n$. Mà với $n \ge 3$ thì $u_{n-1} - 1 \in \mathbb{N}^* \implies u_{n-1} - 1 \ge u_n$ nhưng $u_n > 1998 u_{n-1}$ dẫn đến mâu thuẫn.

*Đáp số:* $n = 2$.

**Nhận xét.** Các bạn gửi lời giải đến đều giải đúng. Lời giải tốt: Nguyễn Xuân Trường, Nguyễn Văn Giáp (Vĩnh Phúc), Hoàng Ngọc Minh (Phú Thọ), Trần Ngọc Diệp (Hà Tây), Đỗ Đình Trúc (Thanh Hóa), Tô Minh Hoàng (Hải Dương), Phạm Văn Thắng (Tp Hồ Chí Minh).

*ĐẶNG HÙNG THẮNG*

---

## Bài T7/278

*Chứng minh rằng:*
$$\sin x + \sin 2x + \sin 3x < \frac{3\sqrt{3}}{2}.$$

**Lời giải. Cách 1** *(dựa vào bất đẳng thức trong tam giác $\sin A + \sin B + \sin C \le \dfrac{3\sqrt{3}}{2}\ (*)$)*. Nếu $1$ trong $3$ số hạng của $f(x) = \sin x + \sin 2x + \sin 3x$ nhỏ thua hoặc bằng $0$ thì $f(x) \le 2 < \dfrac{3\sqrt{3}}{2}$. Vì $f(x)$ là một hàm tuần hoàn chu kì $2\pi$ nên chỉ cần xét $x \in (0, 2\pi]$. Khi $x \in \left[\dfrac{\pi}{3}, \dfrac{\pi}{2}\right]$ thì $\sin 3x \le 0$; khi $x \in \left[\dfrac{\pi}{2}, \pi\right]$ thì $\sin 2x \le 0$ và khi $x \in [\pi, 2\pi]$ thì $\sin x \le 0$.

Do vậy, chỉ cần xét $x \in \left(0, \dfrac{\pi}{3}\right)$ và $f(x) = \sin x + \sin 2x + \sin(\pi - 3x)$, ta được bài toán quen thuộc $(*)$, dấu "=" không xảy ra.

**Cách 2.**
$$f(x) = \sin x + \sin 2x + \sin 3x = \sin 2x + 2\sin 2x \cos x = \sin 2x + 4\sin x \cos^2 x \le 1 + 4\sin x \cos^2 x \qquad (1)$$
Áp dụng BĐT Côsi:
$$1 = \sin^2 x + \frac{\cos^2 x}{2} + \frac{\cos^2 x}{2} \ge 3\sqrt[3]{\frac{\sin^2 x \cos^4 x}{4}} \implies \sin x \cos^2 x \le |\sin x|\cos^2 x \le \frac{2}{3\sqrt{3}} = \frac{2\sqrt{3}}{9} \qquad (2)$$
Từ (1) và (2) có: $f(x) \le 1 + \dfrac{8\sqrt{3}}{9} < \dfrac{3\sqrt{3}}{2}$.

**Nhận xét.** Đây là một bài toán cơ bản và dễ, vì vậy số lượng bài gửi đến tòa soạn lên tới gần 200 bài và đa số lời giải đều đúng. Một số bạn sử dụng BĐT Côsi nhưng không chú ý điều kiện các số hạng phải không âm.

*NGUYỄN VĂN MẬU*

---

## Bài T8/278

*Tìm mọi hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn các điều kiện:*
- a) $f(-x) = -f(x)$ với mọi $x \in \mathbb{R}$;
- b) $f(x + 1) = f(x) + 1$ với mọi $x \in \mathbb{R}$;
- c) $f\left(\dfrac{1}{x}\right) = \dfrac{f(x)}{x^2}$ với mọi $x \ne 0$.

**Lời giải** *(của hầu hết các bạn trong số gần 250 bạn gửi lời giải tới tòa soạn)*. Giả sử $f(x)$ là hàm số thỏa mãn các điều kiện của bài toán.

Từ a) với $x = 0$, $f(0) = -f(0)$ suy ra $f(0) = 0$.

Từ b) với $x = -1$, $f(0) = f(-1) + 1$ suy ra $f(-1) = -1$.

Xét với $x \in \mathbb{R}$, $x \ne 0$ và $x \ne -1$. Ta có:
$$f\left(\frac{x + 1}{x}\right) = f\left(1 + \frac{1}{x}\right) = f\left(\frac{1}{x}\right) + 1 = \frac{f(x)}{x^2} + 1 \qquad (1)$$
Mặt khác:
$$\begin{aligned}
f\left(\frac{x + 1}{x}\right) &= \left(\frac{x + 1}{x}\right)^2 f\left(\frac{x}{x + 1}\right) = \left(\frac{x + 1}{x}\right)^2 f\left(1 - \frac{1}{x + 1}\right) \\
&= \left(\frac{x + 1}{x}\right)^2 \left(1 - f\left(\frac{1}{x + 1}\right)\right) = \left(\frac{x + 1}{x}\right)^2 \left(1 - \frac{1}{(x + 1)^2} f(x + 1)\right) \\
&= \frac{1}{x^2}\left((x + 1)^2 - f(x) - 1\right) \qquad (2)
\end{aligned}$$
Từ (1) và (2) suy ra $f(x) + x^2 = x^2 + 2x - f(x)$, tức là $f(x) = x$.

Ta thấy ngay hàm số $f(x) \equiv x$ thỏa mãn các điều kiện a), b), c). Bởi vậy hàm số $f(x) \equiv x$ là hàm số duy nhất cần tìm.

**Nhận xét.** Hoan nghênh các bạn THCS đã tham gia và giải tốt bài toán này: Nguyễn Minh Sơn (Hà Nội), Nguyễn Trung Kiên, Trần Thị Như Ngọc, Trần Đình Trung (Nghệ An), Ngô Ngọc Khiêm (Quảng Ngãi).

*NGUYỄN MINH ĐỨC*

---

## Bài T9/278

*Cho tam giác $ABC$ có chu vi không đổi $2p$. Gọi $M, N, P$ lần lượt là tâm đường tròn bàng tiếp ứng với các góc $A, B, C$ của $\triangle ABC$. Tìm giá trị nhỏ nhất của chu vi $\triangle MNP$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/282/figures/fig-t9-278.svg' | relative_url }}" alt="Hình vẽ Bài T9/278">
</figure>

**Lời giải. Cách 1** *(của bạn Đỗ Thị Ngọc Quỳnh, 11T, THPT Nguyễn Trãi, Hải Dương — giống như lời giải bài T9/274 THTT 8/2000)*.

Dễ thấy $NP, PM, MN$ là phân giác ngoài các góc $A, B, C$ và $AM, BN, CP$ là phân giác trong các góc $A, B, C$, suy ra $\triangle MNP$ nhọn với các đường cao $MA, NB, PC$. Gọi $J$ là tâm đường tròn ngoại tiếp $\triangle MNP$ thì:
$$S(MNP) = \frac{1}{2}(BC \cdot JM + CA \cdot JN + AB \cdot JP) = pR',$$
ở đây $R'$ là bán kính đường tròn ngoại tiếp $\triangle MNP$. Gọi $r'$ là bán kính đường tròn nội tiếp $\triangle MNP$. Theo bất đẳng thức quen biết $R' \ge 2r'$, ta có:
$$\frac{1}{2} r'(MN + NP + PM) = S(MNP) = pR' \ge 2pr'.$$
Suy ra: $MN + NP + PM \ge 4p$. Đẳng thức xảy ra $\iff \triangle MNP$ đều $\iff \triangle ABC$ đều.

Tóm lại: chu vi $\triangle MNP$ nhỏ nhất khi $\triangle ABC$ đều và giá trị nhỏ nhất đó bằng $4p$.

**Cách 2** *(của bạn Phạm Đức Hiệp, 10T, THPT NK Trần Phú, Hải Phòng)*. Với những nhận xét như cách giải 1. Gọi $I$ là tâm và $r$ là bán kính đường tròn nội tiếp $\triangle ABC$. Ta có:
$$\begin{aligned}
MN &= CM + CN = CI\operatorname{tg}\widehat{CIM} + CI\operatorname{tg}\widehat{CIN} = CI\left(\operatorname{tg}\frac{A + C}{2} + \operatorname{tg}\frac{B + C}{2}\right) \\
&= CI\left(\operatorname{cotg}\frac{B}{2} + \operatorname{cotg}\frac{A}{2}\right) = \frac{r}{\sin\frac{C}{2}} \cdot \frac{\sin\frac{A + B}{2}}{\sin\frac{A}{2}\sin\frac{B}{2}} = 4R\cos\frac{C}{2} \quad \left(\text{vì } r = 4R\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}\right).
\end{aligned}$$
Lại có $\sin A + \sin B \le 2\cos\dfrac{C}{2}$. Vậy $MN \ge 2R(\sin A + \sin B) \implies MN \ge a + b$. Tương tự $NP \ge b + c$; $PM \ge c + a$.

Vậy $MN + NP + PM \ge 2(a + b + c) = 4p$. Đẳng thức xảy ra $\iff A = B = C \iff \triangle ABC$ đều.

**Nhận xét.** Các bạn có lời giải tốt: Trần Thanh Tuấn (Nghệ An), Nguyễn Thị Hồng Hạnh (Buôn Ma Thuột), Nguyễn Hoa Cương (Khánh Hòa), Đoàn Đăng Khoa (Tiền Giang), Hoàng Ngọc Minh (Phú Thọ), Mai Văn Hà (Thanh Hóa), Đào Tuấn Sơn (Hà Nội).

*NGUYỄN MINH HÀ*

---

## Bài T10/278

*Cho hình tứ diện $SABC$ với $SA = SB = SC = 1$. Mặt phẳng $(\alpha)$ thay đổi luôn đi qua trọng tâm $G$ của tứ diện, cắt các cạnh $SA, SB, SC$ lần lượt tại $D, E, F$. Tìm giá trị lớn nhất của biểu thức:*
$$p = \frac{1}{SD \cdot SE} + \frac{1}{SE \cdot SF} + \frac{1}{SF \cdot SD}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/282/figures/fig-t10-278.svg' | relative_url }}" alt="Hình vẽ Bài T10/278">
</figure>

**Lời giải. Cách 1** *(của Lê Mạnh Hùng, 12A, THPT chuyên Vĩnh Phúc và một số bạn khác)*. Vì $G$ là trọng tâm của tứ diện $SABC$ nên đường thẳng $SG$ đi qua trọng tâm $S'$ của tam giác đáy $ABC$ và ta có các hệ thức: $\overrightarrow{SG} = \dfrac{3}{4}\overrightarrow{SS'}$, hay là:
$$4\overrightarrow{SG} = 3\overrightarrow{SS'} = \overrightarrow{SA} + \overrightarrow{SB} + \overrightarrow{SC}.$$
Từ đó ta được:
$$4\overrightarrow{SG} = \frac{SA}{SD}\overrightarrow{SD} + \frac{SB}{SE}\overrightarrow{SE} + \frac{SC}{SF}\overrightarrow{SF}.$$
Theo giả thiết $SA = SB = SC = 1$ nên $\overrightarrow{SG} = \dfrac{1}{4}\left(\dfrac{1}{SD}\overrightarrow{SD} + \dfrac{1}{SE}\overrightarrow{SE} + \dfrac{1}{SF}\overrightarrow{SF}\right)$.

Lại vì $D, E, F, G$ đồng phẳng nên ta có:
$$\frac{1}{4SD} + \frac{1}{4SE} + \frac{1}{4SF} = 1 \iff \frac{1}{SD} + \frac{1}{SE} + \frac{1}{SF} = 4 \qquad (*)$$
Từ $(*)$ suy ra:
$$\frac{1}{SD \cdot SE} + \frac{1}{SE \cdot SF} + \frac{1}{SF \cdot SD} \le \frac{1}{3}\left(\frac{1}{SD} + \frac{1}{SE} + \frac{1}{SF}\right)^2 = \frac{16}{3}.$$
Vậy ta được $p_{\max} = \dfrac{16}{3} \iff SD = SE = SF = \dfrac{3}{4} \iff G \in (\alpha) \parallel (ABC)$.

**Cách 2** *(của Phạm Đức Hiệp, 10CT, THPT NK Trần Phú, Hải Phòng)*. Ta sử dụng hệ tọa độ Đềcác xiên góc $Sxyz$ bằng cách chọn đỉnh $S$ của tứ diện $SABC$ làm gốc tọa độ, nghĩa là $S(0, 0, 0)$ và $A \in Sx$, $B \in Sy$, $C \in Sz$ với $A(1, 0, 0)$, $B(0, 1, 0)$, $C(0, 0, 1)$. Trong hệ tọa độ này, trọng tâm $G$ của tứ diện $SABC$ có tọa độ $G\left(\dfrac{1}{4}, \dfrac{1}{4}, \dfrac{1}{4}\right)$ vì ta có hệ thức $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GS} = \vec{0}$.

Giả sử mặt phẳng $\alpha(DEF)$ có phương trình $ax + by + cz + d = 0$ và các điểm $D, E, F$ có các tọa độ: $D(x_0, 0, 0)$, $E(0, y_0, 0)$, $F(0, 0, z_0)$. Từ đó suy ra $ax_0 = by_0 = cz_0 = -d = \dfrac{1}{4}(a + b + c)$. Vậy:
$$\frac{1}{SD} + \frac{1}{SE} + \frac{1}{SF} = \frac{1}{x_0} + \frac{1}{y_0} + \frac{1}{z_0} = 4.$$
Từ đó ta cũng thu được kết quả $p_{\max} = \dfrac{16}{3}$ như cách giải 1 ở trên.

**Nhận xét.** Đông đảo các bạn từ Hà Nội, Bắc Giang, Phú Thọ, Thái Nguyên, Nam Định, Thanh Hóa, Thừa Thiên – Huế, Khánh Hòa, Gia Lai, Đắk Lắk, Tp Hồ Chí Minh, Đồng Nai, Đồng Tháp, An Giang có lời giải tốt hoặc tổng quát hóa cho chóp $n$-giác $SA_1 A_2 \dots A_n$.

*NGUYỄN ĐĂNG PHÁT*

---

## Bài L1/278

*Một chồng gạch gồm $n$ viên $D_1, D_2, \dots, D_n$ giống hệt nhau, mỗi viên có bề dài $2a$. Chúng được đặt liên tiếp chồng lên nhau trên bàn sao cho viên gạch thứ $i$ tính từ trên xuống nhô ra so với viên gạch thứ $i + 1$ một đoạn $b_i$ ($i = 1, 2, \dots, n - 1$) và viên gạch thứ $D_n$ nhô ra khỏi mép bàn một đoạn $b_n$. Các viên gạch không được gắn với nhau.*
1. *Hỏi $b_i$ có thể có giá trị lớn nhất bằng bao nhiêu so với $a$ để chồng gạch không bị đổ?*
2. *Xác định khoảng cách lớn nhất $d$ giữa mép bàn và mép viên gạch thứ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/282/figures/fig-l1-278.svg' | relative_url }}" alt="Hình vẽ chồng gạch Bài L1/278">
</figure>

**Hướng dẫn giải.**
1. Xét một phần chồng gạch gồm $i$ viên tính từ trên xuống. Mặt chân đế của một viên nào đó là phần diện tích của nó tựa lên viên gạch nằm kề ở dưới. Muốn phần chồng gạch đó không bị đổ thì véctơ trọng lực $\vec{P}_i$ của hệ $i$ viên phải có phương đi qua mặt chân đế của viên thứ $i$. $b_i$ có giá trị lớn nhất khi $\vec{P}_i$ có phương đi qua mép của viên thứ $i + 1$. Áp dụng quy tắc mômen (hay quy tắc hợp lực song song của trọng lực $i - 1$ viên ở trên và trọng lực viên thứ $i$), ta có:
$$P(a - b_i) = [(i - 1)P]b_i \implies b_i = \frac{a}{i}.$$
2. Ta có:
$$d = \sum_{i=1}^n b_i = a\left(1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}\right).$$

**Nhận xét.** Các bạn có lời giải gọn và đúng từ Quảng Nam, Quảng Ngãi, Phú Yên, Hà Nội, Vĩnh Phúc, Hải Dương, Phú Thọ, Nam Định, Nghệ An, Bắc Ninh, Bắc Giang, Hải Phòng, Hà Nam.

*MAI ANH*

---

## Bài L2/278

*Một quả cầu trong suốt bán kính $R$, có chiết suất phụ thuộc bán kính $r$ theo công thức:*
$$n = \frac{R + a}{r + a} \quad \text{với } a \text{ là hằng số dương.}$$
*Chiếu tia sáng tới quả cầu dưới góc tới $\varphi$, tia sáng bị khúc xạ trong quả cầu. Hãy xác định khoảng cách nhỏ nhất từ tâm quả cầu đến tia khúc xạ.*

**Hướng dẫn giải.** Chia quả cầu thành các lớp cầu rất mỏng bằng những mặt cầu đồng tâm $O$ sao cho trong mỗi lớp cầu, như lớp cầu giới hạn bởi $2$ mặt cầu bán kính $r$ và $r + dr$ chẳng hạn, chiết suất có cùng giá trị $n(r)$ và phần tia khúc xạ trong lớp cầu đó xem như một đoạn thẳng $AB$. Áp dụng định luật khúc xạ ánh sáng và định luật hàm số sin trong tam giác $OAB$ trong các lớp cầu kế tiếp từ ngoài vào trong rút ra hệ thức:
$$n_0 R\sin\varphi = n_1(r_1) r_1 \sin\varphi_1 = n_2(r_2) r_2 \sin\varphi_2 = n(r) r \sin\varphi_r = \dots \qquad (1)$$
trong đó $\varphi_1, \varphi_2, \dots$ là góc tới tại các lớp cầu kế tiếp (tại các mặt cầu bán kính $r_1, r_2, \dots$). Theo đề bài, $n_0 = 1 < n_1 < n_2 \dots$ nên $\varphi < \varphi_1 < \varphi_2 \dots$, tia khúc xạ uốn cong về phía tâm $O$, và tới khi $\varphi_r = 90^\circ$ thì tia khúc xạ lại tiếp tục truyền theo hướng ngày càng xa tâm $O$, và do tính đối xứng, cuối cùng tia khúc xạ ló ra khỏi quả cầu với góc ló bằng góc tới $\varphi$. Tại điểm mà $\varphi_r = 90^\circ$ khoảng cách từ tâm quả cầu đến tia khúc xạ là nhỏ nhất và bằng bán kính tại đó: $d_{\min} = r$ (khi $\varphi_r = 90^\circ$).

Theo (1) ta có:
$$R\sin\varphi = n(d_{\min}) \cdot d_{\min} \cdot \sin 90^\circ \implies R\sin\varphi = \left(\frac{R + a}{d_{\min} + a}\right) d_{\min} \implies d_{\min} = \frac{aR\sin\varphi}{a + R(1 - \sin\varphi)}.$$

**Nhận xét.** Đa số các bài gửi đến đều có đáp số đúng nhưng lập luận chưa thật chặt chẽ và chính xác. Các bạn có lời giải và hình vẽ đúng từ Yên Bái, Nghệ An, Hải Dương, Nam Định, Thanh Hóa, Vĩnh Phúc, Hải Phòng, Bắc Giang, Phú Thọ, Đồng Nai, Quảng Nam, Tiền Giang, Đồng Tháp, Phú Yên.

*MAI ANH*
