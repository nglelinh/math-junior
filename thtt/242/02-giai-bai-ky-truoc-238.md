---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/238 – T10/238 và L1/238 – L2/238)"
slug: "02-giai-bai-ky-truoc-238"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 242
month: "08"
year: 1997
magazine_pages: "2–8"
pages: "2–8"
lang: vi
permalink: /thtt/242/02-giai-bai-ky-truoc-238/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 242">
</figure>

## Bài T1/238

**Đề bài.** $A$ và $B$ là hai số có bảy chữ số khác nhau từ $1$ đến $7$. Giả sử $A > B$, hỏi có thể xảy ra trường hợp $A$ chia hết cho $B$ hay không, tại sao?

**Lời giải.** Tổng các chữ số của $A$ cũng như $B$ đều bằng $1 + 2 + 3 + \dots + 7 = 28$, hay là $A, B$ đều đồng dư $1 \pmod{9}$ $(1)$. Giả sử $A$ chia hết cho $B$, ta có $A = B \cdot n$ với $n$ nguyên. Mà $A > B$ nên $n > 1$. Hơn nữa, $A, B$ đều có $7$ chữ số và trong các chữ số $A, B$, chữ số lớn nhất là $7$, bé nhất là $1$ nên $A < 8 \cdot 10^6$ và $B > 10^6$, do đó $n = A : B < 8$, suy ra $1 < n < 8$ $(2)$. Từ $(1)$, ta có thể đặt $B = 9m + 1$ với $m$ nguyên, suy ra $A = B \cdot n = 9mn + n \equiv n \pmod{9}$; nên $n \equiv 1 \pmod{9}$, mâu thuẫn với $(2)$. Vậy, không thể xảy ra $A$ chia hết cho $B$.

**Nhận xét.** Có 235 bài giải; tất cả đều giải đúng, tuy nhiên cách trình bày thường dài dòng hoặc quá vắn tắt. Nhiều bạn ở Ninh Bình, Thái Bình, Hải Dương, Đắk Lắk, Nam Định, Thanh Hóa, Vĩnh Long, Vĩnh Phúc, Bắc Ninh, Nghệ An, TP Hồ Chí Minh, Hà Nội, Quảng Ninh, Bạc Liêu, Quảng Ngãi, An Giang gửi lời giải tốt (tiêu biểu: Lê Hồng Linh, Đinh Thị Thêu, Vũ Thanh Long, Đỗ Mạnh Cường, Lê Anh Vinh, Hoàng Thanh Lâm...).

*ĐẶNG VIỄN*

## Bài T2/238

**Đề bài.** Giả sử $a, b, c$ và $d$ là các số nguyên dương thỏa mãn hai hệ thức:
$$b^2 + 1 = ac \quad \text{và} \quad c^2 + 1 = bd.$$
Chứng minh rằng: $a + c = 3b$ và $b + d = 3c$.

**Lời giải.** Giả sử phương trình
$$x^2 + y^2 + 1 = pxy \quad (1)$$
với $p \in \mathbb{N}^*$ có nghiệm $(x, y)$ với $x, y \in \mathbb{N}^*$.

Gọi tập hợp tất cả các nghiệm này là $M$. Giả sử $(x_0, y_0) \in M$ thỏa mãn $x_0 + y_0 \le x + y$ với mọi $(x, y) \in M$.

- Nếu $x_0 = y_0$ thì thay vào $(1)$ ta có:
  $$2x_0^2 + 1 = px_0^2 \Rightarrow 1 = (p - 2)x_0^2 \Rightarrow p = 3.$$
- Nếu $x_0 \neq y_0$ thì do vai trò bình đẳng của $x$ và $y$ ở $(1)$ nên có thể giả sử $x_0 < y_0$.

Xét phương trình:
$$y^2 - px_0 y + x_0^2 + 1 = 0 \quad (2)$$
với ẩn $y$ thì $y_0$ là một nghiệm của $(2)$.

Gọi $y_1$ là nghiệm còn lại của $(2)$ thì theo định lí Vi-ét ta có:
$$y_0 + y_1 = px_0 \quad \text{và} \quad y_0 y_1 = x_0^2 + 1.$$
Ta có $(x_0, y_1) \in M \Rightarrow y_0 \le y_1$. Từ hai hệ thức trên lại có:
$$x_0^2 + 1 - px_0 = y_1 y_0 - y_0 - y_1 = (y_1 - 1)(y_0 - 1) - 1 \ge x_0^2 - 1$$
(vì $y_1 \ge y_0 > x_0$) $\Rightarrow px_0 \le 2 \Rightarrow p = 1$ hoặc $p = 2$. Nhưng $x^2 + y^2 + 1 > 2xy > xy$ với $x, y \in \mathbb{N}^*$ nên $(1)$ không có nghiệm nguyên dương khi $p = 1$ hoặc $p = 2$.

Chứng tỏ: Nếu $(1)$ có nghiệm nguyên dương với $p \in \mathbb{N}^*$ thì $p = 3$.

Áp dụng kết quả trên vào bài toán ta thấy:
Từ $b^2 + 1 = ac \Rightarrow b^2 + 1 \mathrel{\vdots} c \Rightarrow b^2 + c^2 + 1 \mathrel{\vdots} c$ $(3)$.
Tương tự thì cũng có $c^2 + b^2 + 1 \mathrel{\vdots} b$ $(4)$.
Vì $b^2 + 1 \mathrel{\vdots} c \Rightarrow (b, c) = 1$.

Do đó từ $(3), (4)$ dẫn đến $b^2 + c^2 + 1 \mathrel{\vdots} bc \Rightarrow b^2 + c^2 + 1 = pbc$ với $p \in \mathbb{N}^*$. Do $b, c \in \mathbb{N}^*$ và kết quả đã chứng minh ở trên thì $p = 3 \Rightarrow b^2 + c^2 + 1 = 3bc \Rightarrow ac + c^2 = 3bc \Rightarrow a + c = 3b$ (vì $c \in \mathbb{N}^*$). Tương tự như trên cũng có $b + d = 3c$.

**Nhận xét.**
1. Bài toán trên có thể giải theo những cách khác, nhưng nói chung đều đi đến chứng minh: "Nếu $(1)$ có nghiệm nguyên dương thì $p = 3$ (với $p \in \mathbb{N}^*$)." Chẳng hạn có thể dựa vào $(x_0, y_0) \in M$, nhưng $x_0 \le y,\ \forall (x, y) \in M$ (chứ không xét $x_0 + y_0 \le x + y$ như lời giải trên). Khi đó $(2)$ có các nghiệm $y_0, y_1 \ge x_0 \Rightarrow 2x_0^2 + 1 - px_0^2 \ge 0 \Rightarrow px_0^2 \le 2x_0^2 + 1 \le 3x_0^2 \Rightarrow p \le 3$. Nhưng $px_0 y_0 = x_0^2 + y_0^2 + 1 > 2x_0 y_0 \Rightarrow p > 2$. Từ đó $p = 3$.
2. Một số bạn làm quá gọn nhưng lại mắc sai lầm. Chẳng hạn, trừ từng vế của hai hệ thức ở giả thiết dẫn đến $3b(b + d) = 3c(a + c)$, sau đó "dễ thấy" $b \neq c$ nên $3b = a + c$ và $b + d = 3c$ (!). Hoặc là xét phương trình $X^2 - 3bX + b^2 + 1 = 0$ có 2 nghiệm phân biệt $X_1, X_2$ thỏa mãn $X_1 + X_2 = 3b$ và $X_1 X_2 = b^2 + 1$, mà $a \cdot c = b^2 + 1$ "nên" $a + c = 3b$ (!).
3. Các bạn có lời giải đúng và trình bày mạch lạc hơn là: Nguyễn Sơn Hải (Thanh Hóa), Hoàng Tùng (Bắc Ninh), Lưu Tiến Đức (Hà Tây), Phạm Ngọc Huy (Đồng Nai), Nguyễn Thị Minh Thoa (Hà Nội), Nguyễn Ngọc An Phương (Tiền Giang), Trần Quốc Hùng (Nghệ An), Trần Vĩnh Trung (Trà Vinh), Trần Nguyễn Thọ (Hà Tĩnh), Trần Tuấn Anh (Khánh Hòa), Đặng Ngọc Tuấn (Thái Bình).

*LÊ THỐNG NHẤT*

## Bài T3/238

**Đề bài.** Giải phương trình:
$$x^3 + 2\sqrt{7}x^2 + 7x + \sqrt{7} - 1 = 0.$$

**Lời giải.**
$$\begin{aligned}
x^3 + 2\sqrt{7}x^2 + 7x + \sqrt{7} - 1 = 0 &\Leftrightarrow x(x + \sqrt{7})^2 + \sqrt{7} - 1 = 0 \\
&\Leftrightarrow x\left((x + \sqrt{7})^2 - 1\right) + x + \sqrt{7} - 1 = 0 \\
&\Leftrightarrow x(x + \sqrt{7} + 1)(x + \sqrt{7} - 1) + (x + \sqrt{7} - 1) = 0 \\
&\Leftrightarrow (x + \sqrt{7} - 1)\left[x^2 + (\sqrt{7} + 1)x + 1\right] = 0.
\end{aligned}$$

- Nếu $x + \sqrt{7} - 1 = 0$ thì ta có $x_1 = 1 - \sqrt{7}$ $(1)$.
- Nếu $x^2 + (\sqrt{7} + 1)x + 1 = 0$ thì ta có:
  $$\Delta = (\sqrt{7} + 1)^2 - 4 = 4 + 2\sqrt{7} > 0.$$
  Vậy có:
  $$x_2 = \frac{-(\sqrt{7} + 1) + \sqrt{4 + 2\sqrt{7}}}{2} \quad (2), \qquad x_3 = \frac{-(\sqrt{7} + 1) - \sqrt{4 + 2\sqrt{7}}}{2} \quad (3).$$

Tóm lại phương trình có 3 nghiệm $(1), (2), (3)$ như trên.

**Nhận xét.** Có rất nhiều bạn gửi lời giải. Hầu hết các lời giải đều giải đúng như lời giải trên.

*TỐ NGUYÊN*

## Bài T4/238

**Đề bài.** Cho tứ giác $ABCD$ với hai đường chéo vuông góc và $AB > CD$. Chứng minh rằng $ABCD$ không phải là tứ giác ngoại tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-02-t4-238.svg' | relative_url }}" alt="Hình minh họa Bài T4/238 — Tứ giác ABCD có hai đường chéo vuông góc tại O">
  <figcaption>Minh họa Bài T4/238</figcaption>
</figure>

**Lời giải.** Điều kiện $AB > CD$ phải thay bằng $AB < BC < CD$ thì đề bài mới đúng (hoặc $AB \neq BC \neq CD$).

Theo định lí Pi-ta-go ta có:
$$\begin{aligned}
BC^2 - AB^2 &= (CO^2 + BO^2) - (BO^2 + OA^2) \\
&= (CO^2 + DO^2) - (OA^2 + DO^2) \\
&= CD^2 - AD^2.
\end{aligned}$$
Dẫn đến:
$$(BC + AB)(BC - AB) = (CD + AD)(CD - AD) \quad (1).$$
Nhưng do $BC < CD$ nên $BO < OD$. Do đó:
$$AB < AD \quad \text{và từ đó ta có} \quad BC + AB < CD + AD \quad (2).$$
Từ $(1)$ và $(2)$ suy ra: $BC + AD > CD + AB$ (đpcm).

**Nhận xét.** Nhiều bạn ở Bắc Ninh, Hải Dương, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên – Huế, Khánh Hòa, Đồng Nai, TP Hồ Chí Minh, An Giang, Bạc Liêu đã nhận xét đúng về sơ suất của đề bài và đã giải sau khi thay đổi lại giả thiết (tiêu biểu: Trương Thị Thảo, Hoàng Tùng, Trần Quang Đại, Lê Anh Vinh, Đàm Mạnh Tuấn, Phan Viết Bắc, Trần Tuấn Anh, Hoàng Thanh Lâm...).

*VŨ KIM THỦY*

## Bài T5/238

**Đề bài.** Cho tam giác $ABC$ với các điểm $M$ (nằm giữa $B, C$); $N$ (nằm giữa $C, A$); $P$ (nằm giữa $A, B$). Gọi $A_1, B_1, C_1$ là các trung điểm tương ứng của $AM, BN, CP$. Chứng minh rằng tỉ số diện tích các tam giác $A_1B_1C_1, MNP$ không phụ thuộc vào vị trí của các điểm $M, N, P$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-02-t5-238.svg' | relative_url }}" alt="Hình minh họa Bài T5/238 — H.1, H.2, H.3">
  <figcaption>Hình 1, Hình 2 và Hình 3 minh họa Bài T5/238</figcaption>
</figure>

**Lời giải.** Trước hết ta phát biểu và chứng minh bổ đề sau đây: *"Nếu lấy trên các cạnh $BC, CA, AB$ của tam giác $ABC$ các điểm tương ứng $M, N, P$ và các điểm $M_1, N_1, P_1$ lần lượt đối xứng với $M, N, P$ qua các trung điểm tương ứng của $BC, CA, AB$ thì diện tích các tam giác $M_1N_1P_1$ và $MNP$ bằng nhau."*

Đặt $a, b, c$ và $x, y, z$ là các độ dài của $BC, CA, AB$ và $BM, CN, AP$, ta có các số đo ghi trong Hình 1 và Hình 2. Coi $S(ABC)$ là đơn vị, ta có chẳng hạn trong H.1: $S(BMP) = x(c - z) : ac$, ... Do đó, từ $\triangle ABC$, ta có thể so sánh hai tam giác đang xét bằng cách so sánh tổng diện tích của ba tam giác còn lại trong hai trường hợp tương ứng như sau.

$A_2, B_2, C_2$ cùng tương ứng thuộc $B_0C_0, C_0A_0, A_0B_0$ (với $A_0, B_0, C_0$ là trung điểm các cạnh $BC, CA, AB$, và $A_2, B_2, C_2$ đối xứng với $A_1, B_1, C_1$ qua các trung điểm tương ứng của $B_0C_0, C_0A_0, A_0B_0$). Áp dụng bổ đề trên, ta có $S(A_2B_2C_2) = S(A_1B_1C_1)$. Ta có $\triangle ABC \sim \triangle A_0B_0C_0$ (cạnh tương ứng song song). Trên hai cạnh tương ứng $BC$ và $B_0C_0$ ta có $A_2B_0 : A_2C_0 = A_1C_0 : A_1B_0 = MB : MC$ (vì $A_1B_0 \parallel MC$), suy ra $A_2$ và $M$ là hai phần tử tương ứng trong hai tam giác đồng dạng đó. Tương tự, ta cũng có các phần tử tương ứng: $B_2$ với $N$, $C_2$ với $P$. Vậy $\triangle A_2B_2C_2$ tương ứng với $\triangle MNP$ và do đó chúng đồng dạng, và ta có:
$$S(A_2B_2C_2) : S(MNP) = 0{,}5^2 = 0{,}25 = \text{kđ}.$$
Mà $S(A_1B_1C_1) = S(A_2B_2C_2)$ nên ta có đpcm.

**Nhận xét.** Có 74 bài giải, tất cả đều giải đúng với các cách giải khác nhau. Trong số đó, có thể nêu cách giải đặc sắc sau đây (tiếc rằng người giải không ghi tên và địa chỉ): Gọi $I, J, K$ là các trung điểm tương ứng của $MN, NP, PM$, ta có chẳng hạn $B_1I \parallel A_1K$ (vì cùng $\parallel AB$), suy ra $S(B_1A_1K) = S(IA_1K)$, ... sau đó dựa vào lục giác lồi $A_1KB_1IC_1J$ để chứng minh $S(A_1B_1C_1) = S(IJK) = 0{,}25\, S(MNP)$ bằng cách so sánh tổng diện tích ba tam giác còn lại tương ứng. Các bạn có lời giải tốt đến từ Hải Dương, Thanh Hóa, Nam Định, Nghệ An, Vĩnh Phúc, Hà Tĩnh, Thái Bình.

*ĐẶNG VIỄN*

## Bài T6/238

**Đề bài.** Cho dãy số thực $\{x_n\}$ thỏa mãn các điều kiện: $x_1 = 2$; $x_{n+1} = \dfrac{x_n^4 + 1}{5x_n}$, $\forall n \ge 1$.
Chứng minh các bất đẳng thức sau:
$$\frac{1}{5} < x_{n+1} < 2 \quad \forall n \ge 1.$$

**Lời giải** *(của Trần Tuấn Anh – 9 Toán, Trường Lê Quí Đôn, Nha Trang).*
Vì $x_1 = 2 > 0$ nên từ công thức xác định dãy $\{x_n\}$ suy ra $x_n > 0\ \forall n \ge 1$. Do đó, $\forall n \ge 1$ ta có:
$$x_{n+1} = \frac{1}{5x_n}\left(x_n^4 + \frac{1}{3} + \frac{1}{3} + \frac{1}{3}\right) \ge \frac{4}{5x_n}\sqrt[4]{x_n^4 \cdot \frac{1}{27}} = \frac{4\sqrt[4]{3}}{15}.$$
*(Chú thích: trong bản in gốc viết $\frac{4\sqrt{3}}{15}$ nhưng tính đúng là $\frac{4\sqrt[4]{3}}{15} \approx 0{,}3509 > \frac{2}{7} \approx 0{,}2857 > \frac{1}{5}$ nên toàn bộ lập luận sau đó vẫn hoàn toàn đúng.)*

Hơn nữa, dễ thấy $x_n$ là số hữu tỉ $\forall n \ge 1$. Vì thế, $x_n \neq \sqrt[4]{\dfrac{1}{3}}\ \forall n \ge 1$. Suy ra, dấu "$=$" trong bất đẳng thức trên không thể xảy ra, nghĩa là ta có:
$$x_{n+1} > \frac{4\sqrt[4]{3}}{15} \quad \forall n \ge 1 \quad (1).$$

Tiếp theo, bằng phương pháp quy nạp theo $n$, ta sẽ chứng minh:
$$x_{n+1} \le 1{,}7 \quad \forall n \ge 1 \quad (2).$$

Với $n = 1$ ta có: $x_2 = \dfrac{2^4 + 1}{10} = 1{,}7$.

Giả sử đã có $(2)$ với $n = k$ ($k \ge 1$). Khi đó:
$$x_{k+1}^3 \le (1{,}7)^3 = 4{,}913 < 5 \Rightarrow x_{k+1}^4 < 5x_{k+1} \quad (\text{do } x_{k+1} > 0) \quad (3).$$
Hơn thế, từ $(1)$ ta còn có:
$$x_{k+1} > \frac{2}{7} \quad \left(\text{do } \frac{4\sqrt[4]{3}}{15} > \frac{2}{7}\right) \Rightarrow 3{,}5x_{k+1} > 1 \quad (4).$$
Từ $(3)$ và $(4)$ suy ra:
$$x_{k+1}^4 + 1 < 8{,}5x_{k+1} \Leftrightarrow \frac{x_{k+1}^4 + 1}{5x_{k+1}} < 1{,}7,$$
hay $x_{k+2} < 1{,}7$. Điều này cho thấy ta cũng có $(2)$ với $n = k + 1$.

Theo nguyên lí quy nạp, $(2)$ được chứng minh $\forall n \ge 1$.

Vậy, tóm lại:
$$\frac{4\sqrt[4]{3}}{15} < x_{n+1} \le 1{,}7 \quad \forall n \ge 1 \quad (*).$$
Do $\dfrac{4\sqrt[4]{3}}{15} > \dfrac{1}{5}$ và $1{,}7 < 2$ nên từ các bất đẳng thức trên ta có các bất đẳng thức cần chứng minh trong đề bài.

**Nhận xét.**
1. Bằng phương pháp khảo sát hàm số, các bạn Trần Nam Dũng (11T PTTH Phan Bội Châu, Vinh) và Phùng Đức Tuấn (11CT PTNK Hải Hưng) cũng đã chứng minh được các bất đẳng thức $(*)$.
2. Bằng phương pháp của Lời giải nêu trên, các bạn Hoàng Tùng (lớp 9 Trường NK Tiên Sơn, Bắc Ninh) và Lê Hồng Hà (11A PTCT ĐHSP Vinh) đã chứng minh được rằng $\dfrac{4\sqrt[4]{3}}{15} < x_n < \dfrac{3}{2}\ \forall n \ge 3$. Tuy nhiên, cũng bằng phương pháp đó, ta còn có thể chứng minh được bất đẳng thức chặt hơn: $\dfrac{4\sqrt[4]{3}}{15} < x_n < \dfrac{5}{4}\ \forall n \ge 3$.
3. Đa số các bạn gửi lời giải tới Tòa soạn đều chứng minh bài toán bằng phương pháp khảo sát hàm số. Nhiều bạn đã cố gắng chứng minh rằng dãy $\{x_n\}$ là dãy giảm thực sự. Tuy nhiên, tất cả các chứng minh của các bạn đều sai, do các bạn đã mắc phải một trong các sai lầm sau: nhầm lẫn trong so sánh các số; không thuộc các tính chất cơ bản của bất đẳng thức; không nắm vững các suy luận lôgic cơ bản (chẳng hạn cho rằng "Nếu không có $x_{n+1} > x_n\ \forall n \ge 1$ thì phải có $x_n < x_{n+1}\ \forall n \ge 1$").
4. Do sơ suất, đề bài đã được in ra không chính xác ($x_n$ đã thế chỗ $x_{n+1}$ trong dãy bất đẳng thức cần chứng minh). Sơ suất này đã được tất cả các bạn gửi lời giải mở lòng khoan dung mà lượng thứ cho.

*NGUYỄN KHẮC MINH*

## Bài T7/238

**Đề bài.** Hãy xác định tất cả các bộ ba số thực $(a, b, c)$ sao cho hàm:
$$f(x) = ax^3 + bx^2 + cx + 1$$
có tính chất: $|f(x)| \le 1$ với mọi $x \in [-1; 1]$. *(Trong bản in gốc in nhầm $bx^2$ thành $6x^2$.)*

**Lời giải.** Từ $f(x) \le 1\ \forall x \in [-1; 1]$ suy ra:
$$x(ax^2 + bx + c) \le 0 \quad \forall x \in [-1; 1].$$
Từ đó ta còn có: $-x(ax^2 - bx + c) \le 0\ \forall x \in [-1; 1]$.
Suy ra: $-x^2\left[(ax^2 + c)^2 - b^2x^2\right] \ge 0\ \forall x \in [-1; 1]$. Dẫn tới:
$$(ax^2 + c)^2 \le b^2 x^2 \quad \forall x \in [-1; 1] \quad (*).$$

Cho $x = 0$, từ $(*)$ ta được $c = 0$. Khi đó $f(x)$ là hàm:
$$f(x) = ax^3 + bx^2 + 1.$$
Do $-1 \le f(x) \le 1\ \forall x \in [-1; 1]$ nên $-1 \le f(1) \le 1$ và $-1 \le f(-1) \le 1$, hay:
$$\begin{cases} -1 \le a + b + 1 \le 1 \\ -1 \le -a + b + 1 \le 1. \end{cases}$$
Suy ra:
$$-2 \le b \le 0 \quad (1)$$
và
$$\begin{cases} -(b + 2) \le a \le -b \\ -(b + 2) \le -a \le -b \end{cases} \Rightarrow |a| \le \min\{-b, b + 2\} \quad (2).$$

Ngược lại, với $c = 0$ và $a, b$ thỏa $(1), (2)$ ta có: với $x \in [-1; 1]$ thì:
$$ax \le |ax| \le |a| \le -b \Rightarrow ax + b \le 0,$$
$$ax \ge -|ax| \ge -|a| \ge -(b + 2) \Rightarrow ax + b \ge -2.$$
Như vậy: $-2 \le ax + b \le 0\ \forall x \in [-1; 1]$. Suy ra:
$$-2 \le -2x^2 \le ax^3 + bx^2 \le 0 \quad \forall x \in [-1; 1],$$
hay $|f(x)| \le 1\ \forall x \in [-1; 1]$.

Vậy, tất cả các bộ ba số cần tìm là tất cả các bộ $(a, b, 0)$ với $a, b$ thỏa $(1)$ và $(2)$.

**Nhận xét.** Có rất nhiều bạn gửi lời giải tới Tòa soạn, tuy nhiên có rất ít lời giải đúng. Các bạn sau đây có lời giải đúng: Vũ Duy Tuấn (Bắc Giang), Lê Xuân Thành (Quảng Ninh), Lê Tuấn Anh (ĐHKHTN – ĐHQG Hà Nội), Trần Nam Dũng (Nghệ An), Hồ Sỹ Ngọc (TP HCM), Trần Chí Hòa (Quảng Bình), Trần Thanh Tùng (TP HCM) và Mai Thanh Dũng (Đắk Lắk).

*NGUYỄN KHẮC MINH*

## Bài T8/238

**Đề bài.** Xác định các góc của tam giác $ABC$ biết rằng:
$$A + C = 120^\circ \quad \text{và} \quad \frac{b + c}{b + a} = 2\cos C - 1.$$

**Lời giải.** Các bài giải gửi đến được chia thành ba nhóm. Nhóm 1 giải theo phương pháp chủ yếu dựa vào biến đổi lượng giác. Nhóm 2 giải theo phương pháp chủ yếu dựa vào biến đổi đại số và nhóm 3 kết hợp giữa hình học, lượng giác và đại số.

**Cách 1.** Từ giả thiết, suy ra ngay $B = 60^\circ$ và (dùng định lí hàm số sin):
$$\frac{\sin B + \sin C}{\sin B + \sin A} = 2\cos C - 1 \Leftrightarrow \frac{\dfrac{\sqrt{3}}{2} + \sin(120^\circ - A)}{\dfrac{\sqrt{3}}{2} + \sin A} = 2\cos(120^\circ - A) - 1$$
$$\Leftrightarrow \frac{\dfrac{\sqrt{3}}{2} + \dfrac{\sqrt{3}}{2}\cos A + \dfrac{1}{2}\sin A}{\dfrac{\sqrt{3}}{2} + \sin A} = 2\left(-\frac{1}{2}\cos A + \frac{\sqrt{3}}{2}\sin A\right) - 1$$
$$\Leftrightarrow 2\sqrt{3}\cos^2 A + 2\sqrt{3}\cos A = -2\sin A \cos A \Leftrightarrow \cos A\left[\sqrt{3}(1 + \cos A) + \sin A\right] = 0 \quad (*).$$
Do $0 < A < 180^\circ$ nên $\sqrt{3}(1 + \cos A) + \sin A > 0$. Vì vậy $(*) \Leftrightarrow \cos A = 0 \Leftrightarrow A = 90^\circ$.
Kết luận: $A = 90^\circ$; $B = 60^\circ$; $C = 30^\circ$.

**Cách 2.** Ta có $B = 60^\circ$. Sử dụng định lí hàm số cos, ta có:
$$\frac{b + c}{b + a} = 2\cos C - 1 \Leftrightarrow \frac{b + c}{b + a} = \frac{a^2 + b^2 - c^2 - ab}{ab} \quad (1).$$
$$\frac{1}{2} = \cos B = \frac{a^2 + c^2 - b^2}{2ac} \Leftrightarrow a^2 + c^2 - b^2 = ac \Leftrightarrow b^2 - c^2 = a^2 - ac \quad (2).$$
Thế $(2)$ vào $(1)$ ta được:
$$\frac{b + c}{b + a} = \frac{a^2 + a^2 - ac - ab}{ab} \Leftrightarrow \frac{b + c}{b + a} = \frac{2a - b - c}{b} \Leftrightarrow (a - 2c)(b + c) = 0 \Leftrightarrow a = 2c.$$
Do vậy $\cos A = 0$, hay $A = 90^\circ$ và $C = 30^\circ$.

**Cách 3.** Từ điều kiện $A + C = 120^\circ$ suy ra $B = 60^\circ$. Hạ $AH \perp BC$. Ta có $\widehat{HAB} = 30^\circ$, $HB = \dfrac{c}{2}$; $HC = a - \dfrac{c}{2}$. Trong tam giác vuông $AHC$:
$$\cos C = \frac{HC}{AC} = \frac{2a - c}{2b}.$$
Suy ra:
$$\frac{b + c}{b + a} = 2\cos C - 1 \Leftrightarrow \frac{b + c}{b + a} = 2\cdot\frac{2a - c}{2b} - 1 \Leftrightarrow b^2 = a^2 - bc + \frac{1}{2}ab - \frac{1}{2}ac$$
$$\Leftrightarrow a^2 + c^2 - ac = a^2 - bc + \frac{1}{2}ab - \frac{1}{2}ac \Leftrightarrow (b + c)(a - 2c) = 0 \Leftrightarrow a = 2c.$$
Do đó $b = c\sqrt{3} \Leftrightarrow \cos C = \dfrac{\sqrt{3}}{2} \Leftrightarrow C = 30^\circ$. Suy ra $A = 90^\circ$.

**Nhận xét.** Rất đông bạn đọc ở khắp các tỉnh thành (Trà Vinh, Lâm Đồng, Bến Tre, Bạc Liêu, Quảng Bình, Thái Bình, Ninh Bình, Tiền Giang, Hà Tây, Thái Nguyên, Bình Định, Vĩnh Long, Bắc Ninh, TP HCM, Nghệ An, Thừa Thiên – Huế, Hà Tĩnh, Bắc Giang, Hưng Yên, Phú Thọ, Nam Định, Hải Phòng, Đắk Lắk, Yên Bái, Vĩnh Phúc, Hải Dương, Đà Nẵng, Phú Yên, Quảng Trị, Quảng Ninh, Hòa Bình, Long An, Khánh Hòa, Gia Lai, Quảng Ngãi, Tây Ninh, Đồng Tháp, Đồng Nai, Hà Nội, Thanh Hóa) gửi lời giải tốt.

*NGUYỄN VĂN MẬU*

## Bài T9/238

**Đề bài.** Chứng minh rằng với mọi tam giác $ABC$ ta luôn có:
$$\sqrt{3}\cos A + 2\cos B + 2\sqrt{3}\cos C \le 4.$$
Khi nào xảy ra dấu "$=$"?

**Lời giải 1.** Có rất nhiều cách giải bài toán này, sau đây xin giới thiệu lời giải của tác giả đề toán. Bất đẳng thức cần chứng minh tương đương với:
$$\cos A + \frac{2}{\sqrt{3}}\cos B + 2\cos C \le \frac{4}{\sqrt{3}},$$
hay là:
$$\frac{\sqrt{3}}{2} \cdot \frac{1}{2}\cos A + 1 \cdot \frac{1}{2}\cos B + 1 \cdot \frac{\sqrt{3}}{2}\cos C \le 1 \quad (1).$$
Gọi $\vec{a} = \dfrac{\overrightarrow{BC}}{BC}$, $\vec{b} = \dfrac{\sqrt{3}}{2}\dfrac{\overrightarrow{CA}}{CA}$ và $\vec{c} = \dfrac{1}{2}\dfrac{\overrightarrow{AB}}{AB}$; thế thì dễ thấy:
$$(1) \Leftrightarrow -(\vec{b}\cdot\vec{c} + \vec{c}\cdot\vec{a} + \vec{a}\cdot\vec{b}) \le 1 \Leftrightarrow \frac{1}{2}\left[\vec{a}^2 + \vec{b}^2 + \vec{c}^2 - (\vec{a} + \vec{b} + \vec{c})^2\right] \le 1.$$
Bất đẳng thức này đúng. Thật vậy, vì $(\vec{a} + \vec{b} + \vec{c})^2 \ge 0$ nên:
$$\frac{1}{2}\left[\vec{a}^2 + \vec{b}^2 + \vec{c}^2 - (\vec{a} + \vec{b} + \vec{c})^2\right] \le \frac{1}{2}(\vec{a}^2 + \vec{b}^2 + \vec{c}^2) = \frac{1}{2}\left(1 + \frac{3}{4} + \frac{1}{4}\right) = 1.$$
Dấu "$=$" xảy ra khi $\vec{a} + \vec{b} + \vec{c} = \vec{0}$, nghĩa là $\vec{a} = \overrightarrow{B'C'}$, $\vec{b} = \overrightarrow{C'A'}$, $\vec{c} = \overrightarrow{A'B'}$, trong đó $B'C' = 1$, $C'A' = \dfrac{\sqrt{3}}{2}$, $A'B' = \dfrac{1}{2}$ và tam giác $A'B'C'$ vuông ở $A'$ có cạnh huyền $B'C' = 1$. Dễ thấy rằng $A'B'C'$ là một nửa tam giác đều, có $\widehat{A'} = 90^\circ, \widehat{B'} = 60^\circ, \widehat{C'} = 30^\circ$.
Vậy, dấu đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ vuông ở $A$ và là một nửa tam giác đều có $\widehat{B} = 60^\circ, \widehat{C} = 30^\circ$.

**Lời giải 2** *(của Trần Hùng Việt, 11A, TH chuyên ban Ba Đình, Nga Sơn, Thanh Hóa và Vũ Hải Châu, trường Lương Văn Tụy, Ninh Bình).*
Bất đẳng thức cần chứng minh tương đương với:
$$\frac{1}{2} + \frac{3}{2} + 2 + \sqrt{3}\cos(B + C) - 2\cos B - 2\sqrt{3}\cos C \ge 0,$$
hay là:
$$\left(\frac{1}{2}\sin^2 B + \frac{3}{2}\sin^2 C - \frac{\sqrt{3}}{2}\sin B \sin C\right) + \left(\frac{1}{2}\cos^2 B + \frac{3}{2}\cos^2 C + 2 + \sqrt{3}\cos B \cos C - 2\cos B - 2\sqrt{3}\cos C\right) \ge 0$$
$$\Leftrightarrow \left(\frac{1}{\sqrt{2}}\sin B - \frac{\sqrt{3}}{\sqrt{2}}\sin C\right)^2 + \left(\frac{1}{\sqrt{2}}\cos B + \frac{\sqrt{3}}{\sqrt{2}}\cos C - \sqrt{2}\right)^2 \ge 0.$$
Bất đẳng thức luôn đúng và đó là đpcm. Dấu đẳng thức xảy ra khi và chỉ khi:
$$\begin{cases} \sin B - \sqrt{3}\sin C = 0 & (i) \\ \cos B + \sqrt{3}\cos C = 2 & (ii). \end{cases}$$
Bình phương hai vế $(i)$ và $(ii)$ rồi cộng vế đối vế, ta được:
$$(\sin^2 B + \cos^2 B) + 3(\sin^2 C + \cos^2 C) + 2\sqrt{3}\cos(B + C) = 4.$$
Từ đó suy ra $-\cos A = 0$ hay $A = 90^\circ$. Từ $(i)$ ta được:
$$\frac{\sin B}{\sin C} = \frac{\sin(C + A)}{\sin C} = \frac{\cos C}{\sin C} = \sqrt{3}$$
hay $\cot C = \sqrt{3}$. Suy ra $\widehat{C} = 30^\circ$ và do đó $\widehat{B} = 60^\circ$.

**Lời giải 3** *(Lời giải vectơ của Trần Nam Dũng, 11T, PTTH Phan Bội Châu, Nghệ An và một số bạn khác).*
Gọi $\vec{e}_1, \vec{e}_2, \vec{e}_3$ lần lượt là các vectơ đơn vị của các cạnh $BC, CA, AB$ của tam giác $ABC$, nghĩa là:
$$\vec{e}_1 = \frac{\overrightarrow{BC}}{BC}, \quad \vec{e}_2 = \frac{\overrightarrow{CA}}{CA}, \quad \vec{e}_3 = \frac{\overrightarrow{AB}}{AB}.$$
Thế thì ta có:
$$0 \le (2\vec{e}_1 + \sqrt{3}\vec{e}_2 + \vec{e}_3)^2 = 4 + 3 + 1 - 2(\sqrt{3}\cos A + 2\cos B + 2\sqrt{3}\cos C).$$
Từ đó ta được: $\sqrt{3}\cos A + 2\cos B + 2\sqrt{3}\cos C \le 4$, đpcm.
Dấu đẳng thức xảy ra khi và chỉ khi:
$$2\vec{e}_1 + \sqrt{3}\vec{e}_2 + \vec{e}_3 = \vec{0} \Leftrightarrow \begin{cases} (\sqrt{3}\vec{e}_2 + \vec{e}_3)^2 = (2\vec{e}_1)^2 \\ (2\vec{e}_1 + \vec{e}_3)^2 = (\sqrt{3}\vec{e}_2)^2 \end{cases} \Leftrightarrow \begin{cases} \vec{e}_2 \cdot \vec{e}_3 = 0 \\ \vec{e}_1 \cdot \vec{e}_3 = -\dfrac{1}{2} \end{cases} \Leftrightarrow \begin{cases} \widehat{A} = 90^\circ \\ \widehat{B} = 60^\circ. \end{cases}$$
Như vậy, dấu đẳng thức xảy ra khi $ABC$ vuông ở $A$ và có $\widehat{B} = 60^\circ, \widehat{C} = 30^\circ$.

**Nhận xét.**
1. Rất đông các bạn tham gia giải bài toán trên đây và đa số cho lời giải vectơ, có đến 278 bạn gửi lời giải đến tòa soạn.
2. Một số bạn có nhận xét rằng bài toán T9/238 này là một trường hợp đặc biệt của bất đẳng thức:
   $$2yz\cos A + 2xz\cos B + 2xy\cos C \le x^2 + y^2 + z^2 \quad (1)$$
   mà các tác giả Trần Tuấn Điệp và Đỗ Mạnh Môn đã đưa ra trong *Toán học và Tuổi trẻ* số 238, tháng 4/1997. Nhiều bạn chứng minh lại bất đẳng thức này bằng phương pháp vectơ hoặc bằng những phương pháp khác, đưa đến chẳng hạn:
   $$(1) \Leftrightarrow (x\sin B - y\sin A)^2 + (x\cos B + y\cos A - z)^2 \ge 0 \quad (1').$$
   Thay $x = 2$, $y = \sqrt{3}$ và $z = 1$ thì được bất đẳng thức cần tìm. Để ý rằng bất đẳng thức $(1')$ đúng với mọi bộ ba số thực $x, y, z$ và $A, B, C$ là các góc của một tam giác.
3. Các bạn có lời giải tốt hơn cả: Nguyễn Hoàng Minh, Nguyễn Quang Lộc, Nguyễn Đức Thọ (Hà Nội); Nguyễn Trọng Tuấn (Yên Bái); Trần Đại Nghĩa, Đào Thu Mai (Hải Dương); Nguyễn Bắc Hải (Hải Phòng); Vũ Hải Châu, Trần Hùng Việt, Lê Xuân Lâm (Ninh Bình); Phạm Trung Thành, Trần Nam Dũng, Nguyễn Cảnh Khánh (Nghệ An); Nguyễn Trung Kiên (Quảng Bình); Nguyễn Văn Đoan (Quảng Nam); Lê Trọng Vinh (Đắk Lắk).

*NGUYỄN ĐĂNG PHÁT*

## Bài T10/238

**Đề bài.** Hai tứ diện $ABCD$ và $A'B'C'D'$ sắp đặt ở trong không gian sao cho: $BC \perp D'A'$, $CA \perp D'B'$, $AB \perp D'C'$, $DA \perp B'C'$, $DB \perp C'A'$. Chứng minh rằng có một điểm $O$ duy nhất sao cho các đường thẳng $OA, OB, OC$ và $OD$ theo thứ tự vuông góc với các mặt phẳng $(B'C'D'), (C'D'A'), (D'A'B')$ và $(A'B'C')$.

**Lời giải.**

*a) Chứng minh tồn tại điểm $O$.* Nếu có điểm $O$ như vậy thì $O$ là điểm chung (điểm đồng quy) của bốn đường thẳng $Ax, By, Cz$ và $Dt$ lần lượt vuông góc với các mặt phẳng $(B'C'D')$, $(C'D'A')$, $(D'A'B')$ và $(A'B'C')$. Ta chứng minh điều đó.

Vì $Ax \perp (B'C'D')$ nên $Ax \perp C'D'$, $By \perp (C'D'A')$ nên $By \perp C'D'$. Lại theo giả thiết, $AB \perp C'D'$, bởi vậy suy ra $Ax$ và $By$ đồng phẳng (vì cùng thuộc mặt phẳng $\alpha$ đi qua $AB$ và vuông góc với $C'D'$). Nhưng trong $\alpha$, $Ax \not\parallel By$. Thật vậy, giả sử $Ax \parallel By$ thế thì $\text{mp}(B'C'D')$ trùng với $\text{mp}(C'D'A')$ và do đó $A', B', C'$ và $D'$ đồng phẳng, trái với giả thiết. Vậy $Ax$ phải cắt $By$, gọi $Ax \cap By = O$.

Chứng minh tương tự, ta được: $Ax$ cắt $Cz$, $Ax$ cắt $Dt$, $By$ cắt $Cz$, $By$ cắt $Dt$. Nhưng $Ax, By$ và $Cz$ không đồng phẳng. Thật vậy, nếu chúng đồng phẳng, giả sử cùng thuộc mặt phẳng $\alpha$ thì $A', B', C'$ và $D'$ thẳng hàng vì cùng nằm trên một đường thẳng $\Delta = (C'D') = (D'A') = (D'B')$ vuông góc với $\alpha$, mâu thuẫn với giả thiết. Ba đường thẳng $Ax, By, Cz$ không đồng phẳng mà đôi một cắt nhau, vậy chúng đồng quy ở một điểm $O$:
$$Ax \cap By = O \in Cz.$$
Chứng minh tương tự:
$$Ax \cap By = O \in Dt,$$
suy ra $Ax, By, Cz$ và $Dt$ đồng quy ở một điểm $O$.

*b) Chứng minh duy nhất.* Giả sử ngoài $O$ còn có $O'$ cũng thỏa mãn điều kiện nêu trên. Thế thì đường thẳng $OO'$ vuông góc với cả bốn mặt phẳng $(B'C'D'), (C'D'A'), (D'A'B')$ và $(A'B'C')$, nên bốn điểm $A', B', C'$ và $D'$ đồng phẳng, mâu thuẫn với giả thiết. Ta được đpcm.

**Nhận xét.**
1. Số bạn tham gia giải bài toán này không nhiều và nói chung, lời giải còn dài dòng, không sáng sủa, đặc biệt là thiếu chính xác (chẳng hạn hai đường thẳng mới đồng phẳng đã vội vàng kết luận cắt nhau, hoặc ba đường thẳng cắt nhau đôi một đã kết luận đồng quy).
2. Nhìn chung, đa số các bạn còn khá lúng túng trong việc giải toán hình học không gian khi sử dụng phương pháp tổng hợp.
3. Có bạn đã chỉ ra rằng thực chất đây là một bài toán dựng hình, và sự tồn tại của hai tứ diện thỏa mãn điều kiện (ví dụ hai tứ diện nội tiếp một hình hộp thoi hay hình lập phương) nằm ngay trong phần kết luận của bài toán.
4. Các bạn có lời giải tốt hơn cả: Nguyễn Sỹ Phong (ĐHSP – ĐHQG Hà Nội), Mai Thanh Dũng (Đắk Lắk), Nguyễn Minh Phương và Trần Anh Tuấn (Phú Thọ).

*NGUYỄN ĐĂNG PHÁT*

## Bài L1/238

**Đề bài.** Hệ vật được bố trí như hình vẽ. Ba vật $1, 2, 3$ khối lượng đều bằng $1\text{ kg}$. Dây nối các vật không dãn. Hệ số ma sát ở mọi mặt tiếp xúc đều bằng $k$ (ma sát ở các ròng rọc không đáng kể). Thả tay cho hệ vật chuyển động thì sau $\sqrt{0{,}75}\text{ s}$ vật $3$ trượt hết chiều dài $0{,}5\text{ m}$ của vật $2$. Tính $k$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-02-l1-238.svg' | relative_url }}" alt="Hình minh họa Bài L1/238 — Hệ ba vật và hai ròng rọc">
  <figcaption>Minh họa Bài L1/238</figcaption>
</figure>

**Hướng dẫn giải.** Có thể giải bằng 2 cách: phương pháp động lực học và phương pháp định luật bảo toàn. Dưới đây là cách giải bằng phương pháp định luật bảo toàn.

Vì các vật nối với nhau bằng sợi dây không giãn nên gia tốc các vật đối với mặt đất bằng nhau và bằng $a$; vật $2$ và vật $3$ chuyển động ngược chiều nhau với cùng gia tốc $a$, từ đó quãng đường thực tế mà vật $2$, vật $3$ đi được là:
$$s = \frac{l}{2} = \frac{0{,}5}{2} = 0{,}25\text{ m} \quad (1).$$
Mặt khác $s = \dfrac{at^2}{2}$, suy ra:
$$a = \frac{2s}{t^2} = \frac{2}{3}\text{ m/s}^2 \quad (2).$$
Khi vật $3$ trượt hết trên vật $2$, thế năng của hệ giảm $\Delta W_t = m_1 g s$ $(3)$. Vận tốc các vật khi đó $v = at$. Động năng của hệ:
$$W_đ = \frac{(m_1 + m_2 + m_3)v^2}{2} \quad (4).$$
Công của lực ma sát:
$$A = F_{ms3} \cdot l + F_{ms2} \cdot s = k m_3 g \cdot l + k (m_3 + m_2) g \cdot s \quad (5).$$
*(Lưu ý: $m_1 = m_2 = m_3 = 1\text{ kg}$.)*
Áp dụng định luật bảo toàn năng lượng $\Delta W_t = W_đ + A$, từ $(1)$–$(5)$ rút ra $k = 0{,}2$.

**Nhận xét.** Hai em có lời giải xuất sắc: Nguyễn Đức Hải (11CL, PTTH Lê Hồng Phong, Nam Định) và Vũ Xuân Hoàng Trí (10A1, PTTH Tân Phú, Định Quán, Đồng Nai), cùng nhiều bạn gửi lời giải đúng và gọn ở Quảng Ninh, Nghệ An, Hải Phòng, Thừa Thiên – Huế, Hà Tây, Phú Yên, Hà Tĩnh, Phú Thọ, Quảng Bình, Thanh Hóa, Đà Nẵng, Quảng Nam, Hải Dương, Yên Bái, Bình Định, Trà Vinh, Quảng Ngãi, Long An.

*MAI ANH*

## Bài L2/238

**Đề bài.** Cho mạch điện xoay chiều như hình vẽ.
$$u_{AB} = 200\sin 100\pi t \text{ (V)}; \qquad R_1 = R_2 = R;$$
$$R^5 + Z_L^5 \le 625 \cdot 10^6 \quad (1), \qquad Z_L Z_C = \frac{3R^2 + Z_L^2}{2} \quad (2).$$
1. Khi $K$ mở, ampe kế $A_1$ chỉ $2\text{ A}$. Tính $C$.
2. Khi $K$ đóng, hãy tìm số chỉ $A_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-02-l2-238.svg' | relative_url }}" alt="Hình minh họa Bài L2/238 — Mạch điện xoay chiều với R1, R2, L, C, khóa K, ampe kế A1, A2 và vôn kế V">
  <figcaption>Minh họa Bài L2/238</figcaption>
</figure>

**Hướng dẫn giải.** Trong từng trường hợp vẽ lại mạch điện và dùng phương pháp giản đồ vectơ để giải.

**1)** Khi $K$ mở, ta có đoạn mạch song song $AB$ gồm 2 nhánh: nhánh 1 gồm $R_1$ và $L$ mắc nối tiếp; nhánh 2 gồm $R_2$ và $C$ mắc nối tiếp. Ta có:
$$Z = \frac{U_{AB}}{I} = 50\sqrt{2}\ \Omega \quad (3).$$
Xét nhánh 1:
$$I_1 = \frac{U_{AB}}{\sqrt{R^2 + Z_L^2}} \quad (4), \qquad \cos\varphi_1 = \frac{R}{\sqrt{R^2 + Z_L^2}} \quad (5).$$
Với nhánh 2:
$$I_2 = \frac{U_{AB}}{\sqrt{R^2 + Z_C^2}} \quad (6), \qquad \cos\varphi_2 = \frac{R}{\sqrt{R^2 + Z_C^2}} \quad (7).$$
Vẽ giản đồ vectơ với $\vec{U}_{AB}$ trên trục gốc (pha), vẽ $\vec{I}_1, \vec{I}_2$, suy ra $\vec{I} = \vec{I}_1 + \vec{I}_2$ hay:
$$I^2 = I_1^2 + I_2^2 + 2 I_1 I_2 \cos(\varphi_1 + \varphi_2) \quad (8).$$
Từ $(1)$–$(8)$, rút ra:
$$R^5 + Z_L^5 = 625 \cdot 10^6, \quad R = Z_L$$
và $R = Z_L = 50\ \Omega$, $Z_C = 100\ \Omega$, hay $C = 31{,}8\ \mu\text{F}$.

**2)** Khi $K$ đóng, ta có sơ đồ $[R_1 \parallel C]\ \text{nt}\ [R_2 \parallel L]$. Dùng phương pháp giản đồ vectơ cho các đoạn mạch $AM, MB$ rồi $AB$. Ta có:
$$\vec{I} = \vec{I}_C + \vec{I}_{R_1} = \vec{I}_L + \vec{I}_{R_2}; \quad \vec{I}_{A_2} = \vec{I}_C - \vec{I}_{R_2}; \quad \vec{U}_{AB} = \vec{U}_{AM} + \vec{U}_{MB}.$$
Từ đó:
$$I_{A_2}^2 = I_{R_2}^2 + I_C^2 - 2 I_{R_2} I_C \sin(\varphi_1 + \varphi_2),$$
$$U_{AB}^2 = U_{AM}^2 + U_{MB}^2 + 2 U_{AM} U_{MB} \cos(\varphi_1 + \varphi_2),$$
với $\cos\varphi_1 = \dfrac{Z_C}{\sqrt{Z_C^2 + R^2}} = \dfrac{2}{\sqrt{5}}$; $\cos\varphi_2 = \dfrac{Z_L}{\sqrt{Z_L^2 + R^2}} = \dfrac{\sqrt{2}}{2}$; $U_{AB} = 100\sqrt{2}\text{ V}$.

Xét tỉ số:
$$\frac{U_{AM}}{U_{MB}} = \frac{Z_{AM}}{Z_{MB}} = \frac{4}{\sqrt{10}}.$$
Từ đó suy ra $U_{AM} \approx 97\text{ V}$; $U_{MB} \approx 77\text{ V}$; $I_{R_2} \approx 1{,}54\text{ A}$; $I_C = 0{,}97\text{ A}$. Và cuối cùng $I_{A_2} \approx 0{,}69\text{ A}$.

**Nhận xét.** Em Nguyễn Văn Thuấn (12B, PTTH Năng khiếu Ngô Sĩ Liên, Bắc Giang) đã có lời giải gọn và đúng.

*MAI ANH*
