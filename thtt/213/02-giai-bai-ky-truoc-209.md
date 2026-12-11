---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 209 — 1994)"
slug: "02-giai-bai-ky-truoc-209"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 213
month: "3"
year: 1995
magazine_pages: "2–7, 13"
pages: "2–7, 13"
lang: vi
permalink: /thtt/213/02-giai-bai-ky-truoc-209/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/213/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Biểu trưng mục Giải bài kì trước">
</figure>

## Bài T1/209

**Đề bài:** Chứng minh rằng phương trình

$$x^3 + y^3 + z^3 - 3xyz = 18^n$$

có nghiệm nguyên $x, y, z \in \mathbb{Z}$ cho mọi số tự nhiên $n$.

**Lời giải:** Với $n = 0$, ta có $18^0 = 1$. Thay $x = 1, y = z = 0$ vào vế trái, được $1$. Vậy phương trình có nghiệm $(1; 0; 0)$.

Với $n > 0$, đặt $k = 2 \cdot 18^{n-1}$, ta có $18^n = 9k$. Thay $x = k$, $y = k + 1$, $z = k - 1$ vào vế trái, được:

$$k^3 + (k+1)^3 + (k-1)^3 - 3k(k+1)(k-1) = 9k = 18^n.$$

Vậy phương trình có nghiệm $(k; k+1; k-1)$. Như vậy, với mọi giá trị tự nhiên của $n$, phương trình đã cho luôn luôn có nghiệm nguyên.

*Nhận xét:* Trong 33 bài giải gửi về tòa soạn chỉ có một bài giải sai. Các bạn có lời giải tốt tiêu biểu: Đàm Truyền Khải (Hà Bắc), Phan Lan Anh (Quảng Ngãi), Trần Việt Bình (Hà Nội), Vũ Hải Đông (Đăk Lăk). — *Đặng Viễn*

---

## Bài T2/209

**Đề bài:** Giải phương trình

$$y^4 + 4y^2 x - 11y^2 + 4xy - 8y + 8x^2 - 40x + 52 = 0. \qquad (1)$$

**Lời giải** *(của Nguyễn Hồng Dung, 8T, Trần Đăng Ninh, Nam Định, Nam Hà)*:

$$(1) \iff (y^4 + 4y^2 x + 4x^2 + 36 - 12y^2 - 24x) + (y^2 + 4x^2 + 16 + 4xy - 8y - 16x) = 0$$

$$\iff (y^2 + 2x - 6)^2 + (y + 2x - 4)^2 = 0$$

$$\iff \begin{cases} y^2 + 2x - 6 = 0 \\ y + 2x - 4 = 0 \end{cases} \iff \begin{cases} y^2 - y - 2 = 0 \\ y + 2x - 4 = 0 \end{cases} \iff \begin{cases} (y - 2)(y + 1) = 0 & (2) \\ 2x = 4 - y & (3) \end{cases}$$

- Nếu $y - 2 = 0 \Rightarrow y = 2$ và từ $(3) \Rightarrow x = 1$.
- Nếu $y + 1 = 0 \Rightarrow y = -1$ và từ $(3) \Rightarrow x = \dfrac{5}{2}$.

Vậy phương trình $(1)$ có 2 nghiệm: $(x, y) = (1, 2)$ và $\left(\dfrac{5}{2}, -1\right)$.

*Nhận xét:* Nhiều bạn học sinh trên cả nước (Hà Bắc, Vĩnh Phú, Hà Tây, Hà Nội, Hải Phòng, Thái Bình, Nam Hà, Thanh Hóa, Nghệ An, Quảng Ninh, Ninh Bình, Hà Tĩnh, Quảng Bình, Quảng Ngãi, Quảng Nam – Đà Nẵng, Bình Định, Phú Yên, Đồng Tháp, Đăk Lăk, Vĩnh Long, TP. Hồ Chí Minh) có lời giải tốt. — *Tố Nguyên*

---

## Bài T3/209

**Đề bài:** Tìm tất cả nghiệm nguyên $(x, y)$ của phương trình

$$(x^2 + y)(x + y^2) = (x - y)^3.$$

**Lời giải** *(của các bạn Võ Quỳnh Anh, Vũ Hải Đông, Nguyễn Anh Hoa, Viên Ngọc Quang)*:

Ta có:

$$(x^2 + y)(x + y^2) = (x - y)^3 \iff 2y^3 + x^2 y^2 + xy - 3x^2 y - 3xy^2 = 0$$

$$\iff y\big(2y^2 + (x^2 - 3x)y + (x + 3x^2)\big) = 0.$$

*(Chú ý: khai triển chính xác cho hệ số tự do là $x + 3x^2$, vì $(x^2+y)(x+y^2) - (x-y)^3 = (x^3 + x^2y^2 + xy + y^3) - (x^3 - 3x^2y + 3xy^2 - y^3) = 2y^3 + (x^2 - 3x)y^2 + (3x^2 + x)y = y(2y^2 + (x^2-3x)y + x + 3x^2)$.)*

- **i)** Nếu $y = 0$ thì $x$ bất kì thuộc $\mathbb{Z}$.
- **ii)** Nếu $y \ne 0$ suy ra $2y^2 + (x^2 - 3x)y + x + 3x^2 = 0$.

Coi đây là phương trình ẩn $y$. Ta có biệt thức:

$$\Delta = (x^2 - 3x)^2 - 8(x + 3x^2) = (x + 1)^2 x(x - 8).$$

Để phương trình có nghiệm nguyên, trước hết $\Delta$ phải là số chính phương, tức là $x(x - 8) = a^2 \iff (x - 4 - a)(x - 4 + a) = 16$ ($a \in \mathbb{N}$). Vì $x - 4 + a \ge x - 4 - a$ và $(x - 4 + a) + (x - 4 - a)$ là chẵn nên ta có bảng sau:

| $x - 4 - a$ | $2$ | $4$ | $-4$ | $-8$ |
| :--- | :---: | :---: | :---: | :---: |
| $x - 4 + a$ | $8$ | $4$ | $-4$ | $-2$ |
| $2x - 8$ | $10$ | $8$ | $-8$ | $-10$ |
| $x$ | $9$ | $8$ | $0$ | $-1$ |
| $y$ | $-6;\ -21$ | $-10$ | $0$ *(loại)* | $-1$ |

Từ bảng trên ta thấy tất cả các nghiệm nguyên của phương trình đã cho là:

$$(9, -6),\ (9, -21),\ (8, -10),\ (-1, -1) \quad \text{và} \quad (k, 0) \text{ với } k \in \mathbb{Z}.$$

*Nhận xét:* Có 43 bạn tham gia giải bài này nhưng chỉ có 20 bạn tìm được đúng tất cả các nghiệm; tiêu biểu có Đặng Đức Hạnh (Nghệ An), Đặng Anh Tuấn, Trần Phú (Hải Phòng), Ngô Văn Sáng, Phạm Nguyễn Thu Trang (Hà Nội). — *Đặng Hùng Thắng*

---

## Bài T4/209

**Đề bài:** Cho tam giác $ABC$ vuông ở $A$. Đường tròn $(I)$ nội tiếp tam giác tiếp xúc với $AB$ và $BC$ ở $P$ và $Q$. Đường thẳng đi qua trung điểm $F$ của $AC$ và tâm $I$ cắt cạnh $AB$ ở $E$. Đường thẳng đi qua $P$ và $Q$ cắt đường cao $AH$ tại $M$. Chứng minh $AE = AM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/213/figures/fig-02-t4-209.svg' | relative_url }}" alt="Hình vẽ bài T4/209 — Tam giác vuông ABC và đường tròn nội tiếp (I)">
  <figcaption>Hình vẽ lời giải Bài T4/209 (trường hợp $AC > AB$).</figcaption>
</figure>

**Lời giải:** Trường hợp $AC > AB$ ($M$ nằm trong $\triangle ABC$): Qua $F$ dựng đường vuông góc với $AC$, cắt tia phân giác $AI$ ở $N$ (cắt $BC$ ở $R$). Nối $N$ với $C$. Gọi $S$ là tiếp điểm của $(I)$ với $AC$.

Suy ra $\triangle ANC$ vuông cân tại $N$ và $A, I, N$ thẳng hàng. Mặt khác $\widehat{IQC} = \widehat{INC} = 90^\circ$ nên tứ giác $QICN$ nội tiếp. Suy ra:

$$\widehat{IQN} + \widehat{ICN} = 180^\circ. \qquad (1)$$

Xét tứ giác nội tiếp $BPIQ$ suy ra:

$$\widehat{IQP} = \frac{\widehat{B}}{2} + \frac{\widehat{BRN}}{2} = \frac{\widehat{FNC} + \widehat{RCN}}{2} = \frac{\widehat{FCN} + \widehat{RCN}}{2} = \frac{2(\widehat{ICQ} + \widehat{RCN})}{2} = \widehat{ICN}. \qquad (2)$$

Từ $(1)$ và $(2)$ ta có $\widehat{IQN} + \widehat{IQP} = 180^\circ$ nên $P, Q, N$ thẳng hàng. Áp dụng định lí Talet cho các cặp đường thẳng song song ($IS \parallel AB \parallel FN$ và $IQ \perp BC, AH \perp BC \Rightarrow IQ \parallel AH$) ta có:

$$\frac{SI}{AE} = \frac{FI}{FE} = \frac{FS}{FA} = \frac{IN}{AN} = \frac{IQ}{AM} \Rightarrow \frac{SI}{AE} = \frac{IQ}{AM}.$$

Mà $SI = IQ \Rightarrow AE = AM$.

Tương tự khi $AB > AC$; còn $AB = AC \Rightarrow M \equiv Q$ dễ dàng suy ra $AE = AM$.

*Nhận xét:* Đa số các bạn chỉ xét một trường hợp và giải còn dài dòng. Nhiều học sinh THCS trên cả nước (Đăk Lăk, Quảng Ngãi, Thừa Thiên – Huế, Hà Tĩnh, Nghệ An, Thanh Hóa, Nam Hà, Thái Bình, Hải Phòng, Hà Bắc, Hà Nội) có lời giải tốt. — *Vũ Kim Thủy*

---

## Bài T5/209

**Đề bài:** Cho đường tròn $(O; R)$ đường kính $AB$. Gọi một trong hai cung nửa đường tròn là $\widehat{AmB}$. Dựng đường tròn $(I; r)$ tiếp xúc với cung $\widehat{AmB}$ và tiếp xúc với $AB$ sao cho $r = \dfrac{R}{3}$.

**Lời giải:** Ta giải bài toán rộng hơn, trong đó $r = kR$ với $0 < k < \dfrac{1}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/213/figures/fig-03-t5-209.svg' | relative_url }}" alt="Hình vẽ dựng đường tròn (I; r) bài T5/209">
  <figcaption>Hình dựng đường tròn $(I; r)$ trong Bài T5/209.</figcaption>
</figure>

**Phân tích:** Giả sử đã dựng được. Gọi $M, N$ lần lượt là tiếp điểm của $(I; r)$ với cung $\widehat{AmB}$ và với $AB$. Ta có $M, I, O$ thẳng hàng và $IN \perp AB$ $(1)$. Gọi $K$ là giao điểm của tia $MN$ với nửa đường tròn $\widehat{AB}$ ($\ne \widehat{AmB}$), ta có các tam giác cân đỉnh $O, I$ là $\triangle OMK$ và $\triangle IMN$. Suy ra $\widehat{K_1} = \widehat{N_1}$ (vì cùng bằng $\widehat{M_1}$). Chúng lại ở vị trí đồng vị, nên $KO \parallel NI$. Kết hợp với $(1)$, ta có $KO \perp AB$, suy ra $K$ là điểm chính giữa của cung $\widehat{AB}$ (khác $\widehat{AmB}$).

**Cách dựng:** Trên tia $KO$ lấy điểm $P$ sao cho $KP = (1 - k)2R$. Gọi $J$ là trung điểm của $KP$ và $N, N'$ là giao điểm của đường tròn $(J; (1-k)R)$ với $AB$. Gọi $M$ là giao điểm của tia $KN$ với cung $\widehat{AmB}$. Kẻ $NI \perp AB$ cắt $MO$ tại điểm $I$. Đường tròn $(I; IM)$ là một nghiệm hình.

**Chứng minh:** Ta có $NI \parallel KJ$ (vì cùng $\perp AB$), $\triangle OMK$ cân (vì $OK = R = OM$), suy ra $\widehat{IMN} = \widehat{MKO} = \widehat{MNI}$, hay $\triangle IMN$ cân đỉnh $I$, và ta có $IM = IN$. Mà $M, I, O$ thẳng hàng và $IN \perp AB$ nên $(I; IM)$ là đường tròn tiếp xúc với $\widehat{AmB}$ và $AB$. Hơn nữa, do $\triangle OMK$ cân đỉnh $O$, $\triangle JNK$ cân đỉnh $J$ nên $OM \parallel NJ$ và ta có:

$$\frac{KN}{KM} = \frac{KJ}{KO} = \frac{(1-k)R}{R} = 1 - k.$$

Suy ra $\dfrac{MN}{MK} = \dfrac{MK - NK}{MK} = 1 - (1 - k) = k$. Vậy $\dfrac{MI}{MO} = \dfrac{MN}{MK} = k$, và $(I; MI)$ là một đường tròn cần dựng.

**Biện luận:** Với $0 < k < \dfrac{1}{2}$, ứng với điểm $N'$ còn có một nghiệm hình nữa, đối xứng với $(I; kR)$ qua $KO$; với $k = \dfrac{1}{2}$ thì $N \equiv O$ và có 1 nghiệm hình duy nhất.

*Nhận xét:* Có 85 bài giải và đều giải đúng. Lời giải tốt gồm có: Vũ Huy Hoàng (Hải Hưng), Đoàn Minh Đức (Thái Bình), Phạm Nguyệt Thu Trang, Nguyễn Cảnh Nam (Hà Nội). — *Đặng Viễn*

---

## Bài T6/209

**Đề bài:** Tìm tất cả các số tự nhiên $n$ sao cho $n^{n+1} + (n+1)^n$ chia hết cho $5$.

**Lời giải** *(của các bạn Trần Anh Sơn, Đào Ngọc Luân, Nguyễn Thị Hải Yến, Đinh Thị Nhung, Đàm Khánh Hòa)*:

Đặt $A = n^{n+1} + (n+1)^n$. Rõ ràng nếu $n \equiv 0 \pmod{5}$ và $n \equiv 4 \pmod{5}$ thì $A \not\vdots 5$.

- **i)** Xét $n \equiv 1 \pmod{5}$, tức $n = 5k + 1$. Khi đó:
  $$A \equiv 1 + 2^{5k+1} \equiv 1 + 2^{k+1} \equiv 4(2^{k-1} - 1) \pmod{5}.$$
  Vậy $A \vdots 5 \iff 2^{k-1} \equiv 1 \pmod{5}$. Giả sử $k - 1 = 4e + r$ ($0 \le r \le 3$). Khi đó $2^{k-1} \equiv 2^r \equiv 1 \pmod{5} \iff r = 0$. Vậy $k = 4e + 1 \Rightarrow n = 20t + 6$.

- **ii)** Xét $n = 5k + 2$. Khi đó:
  $$A \equiv 2^{5k+3} + 3^{5k+2} \equiv 2^{k+3} + 3^{k+2} \equiv 2^{k+2} \cdot 2 + (-2)^{k+2} \equiv 2^{k+2}(2 \pm 1) \not\equiv 0 \pmod{5}.$$

- **iii)** Xét $n = 5k + 3$. Khi đó:
  $$A \equiv 3^{5k+4} + 4^{5k+3} \equiv (-2)^{5k+4} + (-1)^{5k+3} \equiv (-2)^k + (-1)^{k+1} \pmod{5}.$$
  - Nếu $k$ chẵn: $A \equiv 2^k - 1 \equiv 0 \pmod{5} \iff k = 4t \Rightarrow n = 5k + 3 = 20t + 3$.
  - Nếu $k$ lẻ: $A \equiv -2^k + 1 \equiv 0 \pmod{5} \Rightarrow k \vdots 4$, không xảy ra.

**Đáp số:** $n \equiv 3 \text{ hoặc } 6 \pmod{20}$.

*Nhận xét:* Rất nhiều bạn tham gia giải bài này, tuy nhiên có không ít bạn giải sai (thiếu hoặc thừa nghiệm). Lời giải tốt còn có: Phạm Thu Hà (Thái Bình), Nguyễn Vũ Hưng (ĐHSPNN), Phan Hoàng Việt (Quy Nhơn). — *Đặng Hùng Thắng*

---

## Bài T7/209

**Đề bài:** Xét dãy số $\{x_n\}$, $n \ge 1$, xác định bởi $x_1 = \dfrac{4}{3}$ và

$$(2n+1)x_n = 2^n + 2n x_{n-1} \quad \forall n \ge 2.$$

Chứng minh rằng $x_n = \displaystyle\sum_{k=0}^{n} \dfrac{C_n^k}{2k+1}$ với mọi $n \ge 1$.

**Lời giải — Cách 1** *(của nhiều bạn)*: Ta chứng minh bài toán bằng phương pháp quy nạp theo $n$.

Với $n = 1$, dễ thấy $x_1 = \dfrac{4}{3} = \displaystyle\sum_{k=0}^{1} \dfrac{C_1^k}{2k+1}$.

Giả sử điều cần chứng minh đúng với $n = m \ge 1$, nghĩa là $x_m = \displaystyle\sum_{k=0}^{m} \dfrac{C_m^k}{2k+1}$. Khi đó, với chú ý rằng $2^{m+1} = \displaystyle\sum_{k=0}^{m+1} C_{m+1}^k$ và $(m+1) C_m^k = (m+1-k) C_{m+1}^k$ với mọi $k = 0, \dots, m$, ta có:

$$\begin{aligned}
(2m+3)x_{m+1} &= 2^{m+1} + 2(m+1)x_m = \sum_{k=0}^{m+1} C_{m+1}^k + 2(m+1) \sum_{k=0}^{m} \frac{C_m^k}{2k+1} \\
&= \sum_{k=0}^{m+1} C_{m+1}^k + 2 \sum_{k=0}^{m} C_{m+1}^k \frac{m+1-k}{2k+1} = \sum_{k=0}^{m+1} C_{m+1}^k + 2 \sum_{k=0}^{m+1} \frac{(m+1-k) C_{m+1}^k}{2k+1} \\
&= \sum_{k=0}^{m+1} \left[1 + \frac{2(m+1-k)}{2k+1}\right] C_{m+1}^k = (2m+3) \sum_{k=0}^{m+1} \frac{C_{m+1}^k}{2k+1}.
\end{aligned}$$

Từ đó suy ra điều cần chứng minh đúng với $n = m + 1$. Theo nguyên lí quy nạp, bài toán được chứng minh.

**Cách 2** *(của Nguyễn Quang Hải, Trịnh Thế Huynh, Phan Hoàng Việt, Nguyễn Quỳnh và một số bạn khác)*: Xét dãy số $\{a_n\}$, $n \ge 1$, cho bởi:

$$a_n = \int_0^1 (1 + x^2)^n \, dx \quad \text{với mọi } n \ge 1.$$

Ta có $a_1 = \displaystyle\int_0^1 (1 + x^2) \, dx = \left.\left(x + \frac{x^3}{3}\right)\right|_0^1 = \frac{4}{3} = x_1$ $(1)$.

Với $n \ge 2$, tích phân từng phần cho:

$$\begin{aligned}
a_n &= \int_0^1 (1+x^2)^n \, dx = \left. x(1+x^2)^n \right|_0^1 - \int_0^1 2n x^2 (1+x^2)^{n-1} \, dx \\
&= 2^n - 2n \int_0^1 (1+x^2)^n \, dx + 2n \int_0^1 (1+x^2)^{n-1} \, dx = 2^n - 2n a_n + 2n a_{n-1} \\
&\Rightarrow (2n+1)a_n = 2^n + 2n a_{n-1}, \quad \forall n \ge 2. \qquad (2)
\end{aligned}$$

Từ $(1)$ và $(2)$ suy ra $a_n = x_n$ với mọi $n \ge 1$. Do vậy:

$$x_n = \int_0^1 (1 + x^2)^n \, dx = \int_0^1 \sum_{k=0}^{n} C_n^k x^{2k} \, dx = \left.\left(\sum_{k=0}^{n} \frac{x^{2k+1}}{2k+1} C_n^k\right)\right|_0^1 = \sum_{k=0}^{n} \frac{C_n^k}{2k+1}. \quad (\text{Đpcm})$$

*Nhận xét:* Đa số các bạn giải theo cách 1; đặc biệt có hai học sinh bậc THCS giải tốt là Phạm Huy Tùng (Hà Nội) và Nguyễn Anh Hoa (Nam Hà). — *Nguyễn Khắc Minh*

---

## Bài T8/209

**Đề bài:** Ở mỗi ô vuông của một bảng kẻ ô vuông hình chữ nhật kích thước $1964 \times 1994$ được ghi một số có giá trị tuyệt đối không quá $1$. Biết rằng tổng các số ở tất cả các ô vuông trong một hình vuông kích thước $3 \times 3$ bất kì bằng $0$. Chứng minh rằng tổng các số ở tất cả các ô vuông của bảng không vượt quá $3334$.

**Lời giải:** Chia bảng đã cho thành 2 phần: một phần là hình vuông $1964 \times 1964$ và phần còn lại là hình chữ nhật $30 \times 1964$.

Xét bảng $1964 \times 1964$. Chia bảng này thành $655$ phần theo cách sau: phần $1$ là hình vuông $2 \times 2$ nằm ở góc trên bên trái của bảng; phần $2$ là hình vuông $5 \times 5$ ở góc đó của bảng bỏ đi phần $1$; $\dots$; phần $k$ ($2 \le k \le 655$) là hình vuông $[2 + 3(k-1)] \times [2 + 3(k-1)]$ nằm ở góc nói trên của bảng bỏ đi các phần $1, 2, \dots, k-1$. Dễ thấy kể từ phần $2$ trở đi, mỗi phần được phân hoạch thành một số hình vuông $3 \times 3$ rời nhau (tổng bằng $0$) cùng với một chữ $L$ gồm đúng $5$ ô vuông ở góc (tổng không vượt quá $5$), còn phần $1$ gồm $4$ ô vuông (tổng không vượt quá $4$). Từ đó suy ra tổng các số nằm ở tất cả các ô vuông của bảng $1964 \times 1964$ không vượt quá:

$$654 \times 5 + 4 = 3274.$$

Xét bảng $30 \times 1964$. Chia bảng này thành 2 phần: phần $1$ là hình chữ nhật $30 \times 1962$ (chia hết thành các hình vuông $3 \times 3$) và phần $2$ là hình chữ nhật $30 \times 2$. Dễ thấy tổng tất cả các số trong bảng $30 \times 1964$ bằng tổng tất cả các số trong phần $2$. Do tổng tất cả các số trong bảng $30 \times 3$ bằng $0$ và tổng tất cả các số trong bảng $30 \times 1$ không bé hơn $-30$ nên tổng tất cả các số trong phần $2$ không vượt quá $30$.

Tóm lại, tổng tất cả các số trong bảng đã cho không vượt quá $3274 + 30 = 3304$, và vì thế nó không vượt quá $3334$. *(Đpcm)*

*Nhận xét:* Có thể chỉ ra cách điền số đạt đúng tổng $3304$. Đa số các bạn gửi lời giải đều chứng minh được chặn $3304$; tiêu biểu có Phạm Thăng Long, Đinh Trung Hằng (Hà Nội), Đặng Quang Minh (Hà Tây), Trịnh Thế Huynh (Nam Hà), Nguyễn Ngọc Hưng, Trịnh Hữu Trung (Thanh Hóa), Hoàng Mạnh Lương (Nghệ An), Nguyễn Xuân Thắng (Quảng Trị), Lê Anh Vũ (Huế), Vũ Hải Đông (Đăk Lăk). — *Nguyễn Khắc Minh*

---

## Bài T9/209

**Đề bài:** Đường tròn $(I, r)$ nội tiếp tam giác $ABC$ tiếp xúc với các cạnh $BC, CA$ và $AB$ lần lượt ở các điểm $M, N$ và $P$. Dựng các đường tròn nội tiếp các tam giác cong lõm $ANP, BPM$ và $CMN$ và gọi các tiếp điểm trên các cạnh $AP, BM$ và $CN$ lần lượt là $H, J$ và $K$. Đặt $AH = x$, $BJ = y$, $CK = z$. Chứng minh rằng $x + y + z \ge \sqrt{3} r$ *(đề gốc in nhầm $2r$)*. Khi nào thì xảy ra đẳng thức?

**Lời giải** *(của đa số các bạn)*:

Đặt $\alpha = \dfrac{\pi}{4} - \dfrac{A}{4}$, $\beta = \dfrac{\pi}{4} - \dfrac{B}{4}$, $\gamma = \dfrac{\pi}{4} - \dfrac{C}{4}$. Khi đó $\alpha + \beta + \gamma = \dfrac{\pi}{2}$ và $\tan\alpha + \tan\beta = \tan(\alpha + \beta)(1 - \tan\alpha \tan\beta)$, hay:

$$\tan\alpha \tan\beta + \tan\beta \tan\gamma + \tan\gamma \tan\alpha = 1. \qquad (1)$$

Gọi $r_a, r_b$ và $r_c$ lần lượt là các bán kính đường tròn nội tiếp các tam giác cong lõm $APN, BPM$ và $CMN$. Kẻ $OO_1 \perp IN$ (với $O$ là tâm đường tròn nội tiếp tam giác cong lõm $CMN$). Khi đó $O_1 I = OI \sin\dfrac{C}{2}$, hay:

$$r - r_c = (r + r_c)\sin\frac{C}{2} \implies \frac{r_c}{r} = \frac{1 - \sin\dfrac{C}{2}}{1 + \sin\dfrac{C}{2}} = \tan^2\left(\frac{\pi}{4} - \frac{C}{4}\right) = \tan^2\gamma.$$

Vậy $\sqrt{r_c} = \sqrt{r}\tan\gamma$, $\sqrt{r_b} = \sqrt{r}\tan\beta$, $\sqrt{r_a} = \sqrt{r}\tan\alpha$ $(2)$. Từ $(1)$ và $(2)$ suy ra:

$$\sqrt{r_a r_b} + \sqrt{r_b r_c} + \sqrt{r_c r_a} = r(\tan\alpha\tan\beta + \tan\beta\tan\gamma + \tan\gamma\tan\alpha) = r. \qquad (3)$$

Mặt khác $x = \dfrac{r_a}{\tan\frac{A}{2}}$, $y = \dfrac{r_b}{\tan\frac{B}{2}}$, $z = \dfrac{r_c}{\tan\frac{C}{2}}$. Áp dụng $(3)$ và bất đẳng thức Bunhiacôpski, ta thu được:

$$xy + yz + zx = \frac{r_a r_b}{\tan\frac{A}{2}\tan\frac{B}{2}} + \frac{r_b r_c}{\tan\frac{B}{2}\tan\frac{C}{2}} + \frac{r_c r_a}{\tan\frac{C}{2}\tan\frac{A}{2}} \ge \frac{(\sqrt{r_a r_b} + \sqrt{r_b r_c} + \sqrt{r_c r_a})^2}{\tan\frac{A}{2}\tan\frac{B}{2} + \tan\frac{B}{2}\tan\frac{C}{2} + \tan\frac{C}{2}\tan\frac{A}{2}} = r^2.$$

Vậy $(x + y + z)^2 \ge 3(xy + yz + zx) \ge 3r^2$, hay $x + y + z \ge \sqrt{3} r$ *(đpcm)*. Dấu đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

*Nhận xét:* Đa số các bạn gửi bài giải đến tòa soạn đều phát hiện ra sơ suất của đề ra (in $2r$ thay vì $\sqrt{3}r$) và tự sửa theo hướng trên; rất nhiều bạn học sinh từ Hà Nội, Quảng Ngãi, Hà Tĩnh, Quảng Trị, Thanh Hóa, Bà Rịa – Vũng Tàu, Bắc Thái, Nghệ An, Quy Nhơn, Nam Định, Huế, Đà Nẵng, Ninh Bình giải tốt. — *Nguyễn Văn Mậu*

---

## Bài T10/209

**Đề bài:** Kí hiệu $\widehat{BC}, \widehat{CA}, \widehat{AB}, \widehat{DA}, \widehat{DB}$ và $\widehat{DC}$ lần lượt là số đo các góc nhị diện cạnh $BC, CA, AB, DA, DB$ và $DC$ của một tứ diện $ABCD$. Hãy xác định hình tính của tứ diện này nếu biết:

$$\frac{BC}{\sin\widehat{BC}} = \frac{DA}{\sin\widehat{DA}} \quad (i); \qquad \frac{CA}{\sin\widehat{CA}} = \frac{DB}{\sin\widehat{DB}} \quad (ii); \qquad \frac{AB}{\sin\widehat{AB}} = \frac{DC}{\sin\widehat{DC}} \quad (iii).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/213/figures/fig-04-t10-209.svg' | relative_url }}" alt="Hình vẽ tứ diện ABCD bài T10/209">
  <figcaption>Tứ diện $ABCD$ với $DH \perp (ABC)$, $DK \perp BC$ và $HK \perp BC$.</figcaption>
</figure>

**Lời giải** *(của nhiều bạn)*:

Hạ $DH \perp \text{mp}(ABC)$, $DK \perp BC$, thế thì $HK \perp BC$ và được $\widehat{DKH}$ ($= \widehat{BC}$) là góc phẳng nhị diện cạnh $BC$ ở điểm $K$. Gọi $V, S_a, S_b, S_c, S_d$ lần lượt là thể tích và diện tích các mặt đối diện với các đỉnh $A, B, C, D$ của tứ diện. Ta có:

$$\sin\widehat{BC} = \frac{DH}{DK} = \frac{3V / S_d}{2S_a / BC} \implies \frac{BC}{\sin\widehat{BC}} = \frac{2 S_d S_a}{3V}. \qquad (1)$$

Chứng minh tương tự, ta được:

$$\frac{DA}{\sin\widehat{DA}} = \frac{2 S_b S_c}{3V}. \qquad (2)$$

Từ $(1), (2)$ suy ra: $(i) \iff S_b S_c = S_d S_a$. Tương tự: $(ii) \iff S_c S_a = S_d S_b$ và $(iii) \iff S_a S_b = S_d S_c$. Kết quả là:

$$\{(i), (ii), (iii)\} \iff S_a = S_b = S_c = S_d. \qquad (*)$$

Theo một kết quả quen thuộc đã biết, tứ diện $ABCD$ là **gần đều**, nghĩa là:

$$S_a = S_b = S_c = S_d \iff \begin{cases} BC = DA \\ CA = DB \\ AB = DC \end{cases} \qquad (**)$$

*Nhận xét:*
1. Có thể chứng minh $(*) \iff (**)$ dựa trên định lí hình chiếu:
   $$S = S\cos\widehat{BC} + S\cos\widehat{DB} + S\cos\widehat{DC} = S\cos\widehat{CA} + S\cos\widehat{DA} + S\cos\widehat{DC} = S\cos\widehat{AB} + S\cos\widehat{DA} + S\cos\widehat{DB} = S\cos\widehat{BC} + S\cos\widehat{CA} + S\cos\widehat{AB}.$$
   Từ đó suy ra $\widehat{BC} = \widehat{DA}$, $\widehat{CA} = \widehat{DB}$, $\widehat{AB} = \widehat{DC}$, và kết hợp với $(i), (ii), (iii)$ suy ra ngay $BC = DA$, $CA = DB$, $AB = DC$.
2. Bạn Hồ Sĩ Hiển (11CT, Phan Bội Châu, Nghệ An) nêu nhận xét đúng: một tứ diện là gần đều khi và chỉ khi tỉ số giữa hai cạnh đối diện bằng tỉ số giữa sin hai nhị diện tương ứng thuộc hai cạnh ấy.
3. Rất nhiều học sinh giỏi trên cả nước (Hà Nội, Long An, Quy Nhơn, Đăk Lăk, Vĩnh Long, Thái Bình, Nam Định, Vĩnh Phú, Bắc Thái, Ninh Bình, Thanh Hóa, Nghệ An, Hà Tĩnh) có lời giải tốt. — *Nguyễn Đăng Phát*

---

## Bài L1/209

**Đề bài:** Một hạt khối lượng $m = 10^{-3}\text{ kg}$ tích điện dương $q = 3 \cdot 10^{-5}\text{ C}$, được treo bằng dây mảnh $l = 10\text{ cm}$ tạo thành con lắc. Con lắc này được treo trong một tụ điện; khi tụ điện chưa tích điện thì dây treo con lắc vuông góc với các bản tụ. Khi điện trường trong lòng tụ điện đạt cường độ $E = 10^3\text{ V/m}$ thì sức căng của dây treo (lúc con lắc đứng yên) và chu kì dao động của con lắc là bao nhiêu? Giải bài toán trong hai trường hợp:

a) Bản dương tụ điện ở trên.  
b) Bản dương tụ điện ở dưới.

**Hướng dẫn giải:** Khi tụ điện chưa tích điện, sức căng dây $\tau = P$ và $T = 2\pi\sqrt{\dfrac{l}{g}}$. Khi tụ điện tích điện:

- **a)** Bản dương ở trên (lực điện hướng xuống cùng chiều trọng lực):
  $$\tau' = mg + qE, \qquad T' = 2\pi\sqrt{\frac{l}{g'}} \quad \text{với } g' = \frac{\tau'}{m}.$$
  Suy ra $\tau' = 4 \cdot 10^{-2}\text{ N}$ và $T' \approx 0{,}31\text{ s}$.

- **b)** Bản dương ở dưới (lực điện hướng lên ngược chiều trọng lực, $qE > mg$ nên con lắc cân bằng hướng lên trên):
  $$\tau'' = qE - mg, \qquad T'' = 2\pi\sqrt{\frac{l}{g''}} \quad \text{với } g'' = \frac{\tau''}{m}.$$
  Suy ra $\tau'' = 2 \cdot 10^{-2}\text{ N}$ và $T'' \approx 0{,}46\text{ s}$.

*Nhận xét:* Các em có lời giải đúng và gọn tiêu biểu: Hồ Lương Cầu (TP. Hồ Chí Minh), Huỳnh Văn Ngọc, Nguyễn Phan Đức Hùng (Huế), Nguyễn Trọng Phú (Hà Nội), Nguyễn Đình Thịnh (Nghệ An), Nguyễn Ngọc Quang (Nam Hà), Nguyễn Trọng Việt (Hải Hưng). — *OK*

---

## Bài L2/209

**Đề bài:** Cho mạch điện như hình vẽ: $U = 30\text{ V}$; $r = 2\,\Omega$; $R_1 = 6\,\Omega$; $R_2 = 2\,\Omega$. $MN$ là một thanh điện trở đồng tính tiết diện đều có chiều dài $20\text{ cm}$ và tổng điện trở là $10\,\Omega$. Đèn $A$: $15\text{ V} - 37{,}5\text{ W}$. Bỏ qua điện trở của dây nối và ampe kế. Con chạy $C$ có thể chạy từ $N$ đến $M$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/213/figures/fig-05-l2-209.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/209">
  <figcaption>Sơ đồ mạch điện Bài L2/209.</figcaption>
</figure>

1. $C$ chạy từ $N$ đến $M$. Xác định số chỉ của ampe kế $A$ theo độ dài $x = NC$. Độ sáng của đèn thay đổi thế nào?
2. Ở vị trí nào của $C$ thì đèn sáng bình thường?
3. Giả sử công suất tiêu thụ thực của đèn vượt $20\%$ so với công suất định mức thì đèn sẽ bị cháy. Hỏi con chạy $C$ có thể chạy trên toàn bộ thanh $MN$ mà đèn vẫn an toàn không?

**Hướng dẫn giải:** Ta thấy điện trở toàn mạch là $R_{\text{tm}} = r + \big[R_{\text{đ}} \parallel R_1 \parallel (R_2 + R_{NC})\big]$ *(khi xét đoạn mạch tương ứng với $R_{\text{đ}} = \dfrac{U_{\text{đ}}^2}{P_{\text{đ}}} = 6\,\Omega$ và $R_{NC} = \dfrac{x}{2}$)*, tính dòng điện mạch chính $I$ suy ra:

$$I_A = I_1 + I_2 = \frac{15(16 + x)}{32 + 5x}.$$

Khi $x$ tăng, cường độ dòng điện qua đèn là:

$$I_{\text{đ}} = \frac{15(4 + x)}{32 + 5x}$$

tăng và công suất tiêu thụ của đèn tăng. Khi đèn sáng bình thường, $I_{\text{đ}} = 2{,}5\text{ A}$, suy ra $x = 8\text{ cm}$.

Đèn cháy ở công suất $P_{\max} = 45\text{ W}$, mà khi $C$ di chuyển trên toàn bộ $MN$, công suất tiêu thụ luôn thỏa $P < P_{\max}$, suy ra đèn vẫn an toàn.

*Nhận xét:* Các em có lời giải đúng và trình bày gọn tiêu biểu: Nguyễn Tuân (Thái Bình), Nguyễn Quang Tường (Nghệ An), Nguyễn Văn Hoàng (Bình Định), Nguyễn Thành Nhân (Đồng Nai), Đặng Quốc Khánh, Mai Thế Trung (Hà Nội), Đạo Lí (Thái Bình). — *MT*
