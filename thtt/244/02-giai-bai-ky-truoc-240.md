---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/240 – T10/240 và L1/240 – L2/240)"
slug: "02-giai-bai-ky-truoc-240"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 244
month: "10"
year: 1997
magazine_pages: "2–8"
pages: "2–8"
lang: vi
permalink: /thtt/244/02-giai-bai-ky-truoc-240/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/244/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 244">
</figure>

## Bài T1/240
Cho trước $a, b, c$ thuộc đoạn $[n - 1,\; n + 1]$ sao cho $a + b + c = 3n$. Chứng minh rằng:
$$a^2 + b^2 + c^2 \le 3n^2 + 2.$$
Khi nào thì xảy ra dấu bằng?

**Lời giải** *(của bạn Nguyễn Xuân Đồng, 9A Chuyên Quỳnh Phụ, Thái Bình và bạn Hoàng Tùng, 9NK Tiên Sơn, Bắc Ninh)*:

Đặt $a_1 = a - n,\; b_1 = b - n,\; c_1 = c - n$.

Ta có $a_1, b_1, c_1 \in [-1, 1]$ và $a_1 + b_1 + c_1 = a + b + c - 3n = 0$.

Ta có:
$$a^2 + b^2 + c^2 = (a + a_1 - a + n)^2 \dots \text{ hay } (n + a_1)^2 + (n + b_1)^2 + (n + c_1)^2 = 3n^2 + (a_1^2 + b_1^2 + c_1^2). \qquad (1)$$

Vì $(a_1b_1)(b_1c_1)(c_1a_1) = (a_1b_1c_1)^2 \ge 0$ nên trong ba số $a_1b_1,\; b_1c_1,\; c_1a_1$ phải có một số $\ge 0$, chẳng hạn $a_1b_1 \ge 0$.

Khi đó:
$$2 \ge 2c_1^2 = c_1^2 + (-c_1)^2 = c_1^2 + (a_1 + b_1)^2 = a_1^2 + b_1^2 + c_1^2 + 2a_1b_1 \ge a_1^2 + b_1^2 + c_1^2. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $a^2 + b^2 + c^2 \le 3n^2 + 2$.

Dấu "$=$" xảy ra khi và chỉ khi
$$\begin{cases} c_1^2 = 1 \\ a_1 b_1 = 0 \end{cases} \Leftrightarrow \begin{cases} a_1 = 0,\; c_1 = \pm 1 \Rightarrow b_1 = \mp 1 \\ \text{hoặc } b_1 = 0,\; c_1 = \pm 1 \Rightarrow a_1 = \mp 1. \end{cases}$$

Tóm lại: Dấu bằng xảy ra khi và chỉ khi trong ba số $a, b, c$ có một số bằng $n$, một số bằng $n - 1$ và một số bằng $n + 1$.

*Nhận xét:* Rất đông bạn tham gia giải bài này; nhiều bạn ở Hà Tĩnh, Bắc Ninh, Thanh Hóa, Hải Dương, Vĩnh Phúc, Quảng Ninh, Phú Yên, TP. Hồ Chí Minh, Hà Nội, Thừa Thiên – Huế, Nghệ An, Hòa Bình (tiêu biểu: Nguyễn Viết Tú, Nguyễn Đăng Quý, Nguyễn Anh Tuấn, Phạm Ngọc Huy, Trần Ngọc Cường, Bùi Lê Na...) có lời giải ngắn gọn.

*ĐẶNG HÙNG THẮNG*

## Bài T2/240
Giải phương trình nghiệm nguyên:
$$x^2y^2 - x^2 - 8y^2 = 2xy. \qquad (1)$$

**Lời giải** *(của Trần Đức Hiệu, 8T, Hàn Thuyên, Nam Định)*:

- Dễ thấy phương trình có nghiệm $x = y = 0$.
- Với $x, y \ne 0$, ta có:
  $$(1) \Leftrightarrow y^2(x^2 - 7) = (x + y)^2. \qquad (2)$$

Từ $(2)$ suy ra $x^2 - 7$ là bình phương của một số nguyên:
$$x^2 - 7 = a^2 \quad (a \in \mathbb{Z}). \qquad (3)$$
$$(3) \Leftrightarrow x^2 - a^2 = 7 \Leftrightarrow (|x| - |a|)(|x| + |a|) = 7 \Rightarrow \begin{cases} |x| + |a| = 7 \\ |x| - |a| = 1 \end{cases} \Rightarrow |x| = 4 \text{ hay } x = \pm 4.$$

- Thay $x = 4$ vào $(2)$ ta được $9y^2 = (y + 4)^2 \Rightarrow (y + 1)(y - 2) = 0 \Rightarrow y = -1$ hoặc $y = 2$.
- Thay $x = -4$ vào $(2)$ ta được $9y^2 = (y - 4)^2 \Rightarrow (y - 1)(y + 2) = 0 \Rightarrow y = 1$ hoặc $y = -2$.

Vậy phương trình $(1)$ có các nghiệm nguyên $(x, y)$ là: $(0, 0);\; (4, -1);\; (4, 2);\; (-4, 1);\; (-4, -2)$.

*Nhận xét:* Nhiều bạn ở Vĩnh Phúc, Hà Tây, Hòa Bình, Hà Nội, Hải Phòng, Hải Dương, Hưng Yên, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Đắk Lắk, Quảng Ngãi, Khánh Hòa, Đồng Nai, TP. Hồ Chí Minh, An Giang có lời giải tốt.

*TÔ NGUYÊN*

## Bài T3/240
Chứng minh bất đẳng thức:
$$(1 + 2^2)(1 + 2^{2^2})(1 + 2^{2^3})\cdots (1 + 2^{2^n}) < \frac{1}{3}\cdot 2^{2^{n+1}}.$$

**Lời giải** *(của bạn Trần Tuấn Anh, 9 Toán, Lê Quý Đôn, Nha Trang, Khánh Hòa)*:

Gọi vế trái là $F_n$. Ta chứng minh:
$$F_n = \frac{1}{3}\left(2^{2^{n+1}} - 1\right) \qquad (*)$$
bằng phương pháp quy nạp toán học.

- Với $n = 1$ thì $F_1 = 1 + 2^{2^1} = 5 = \dfrac{1}{3}(2^{2^2} - 1)$ nên công thức đúng.
- Giả sử công thức đúng với $n = k$, tức là $F_k = \dfrac{1}{3}(2^{2^{k+1}} - 1)$. Ta chứng minh công thức đúng với $n = k + 1$. Thật vậy:
  $$F_{k+1} = (1 + 2^{2^{k+1}})F_k = (1 + 2^{2^{k+1}})\cdot \frac{1}{3}\left(2^{2^{k+1}} - 1\right) = \frac{1}{3}\left(2^{2^{k+2}} - 1\right).$$

Chứng tỏ công thức $(*)$ đúng với mọi $n \in \mathbb{N}^*$. Từ đó suy ra:
$$F_n = \frac{1}{3}\left(2^{2^{n+1}} - 1\right) < \frac{1}{3}\cdot 2^{2^{n+1}}.$$

*Nhận xét:*
1. Hầu hết các bạn đều nhận ra khi nhân vế trái với $3 = 2^2 - 1$ thì liên tiếp sử dụng hằng đẳng thức $(a - b)(a + b) = a^2 - b^2$ ta được kết quả là $2^{2^{n+1}} - 1$. Tuy nhiên chỉ có một số bạn chứng minh chặt chẽ bằng phép quy nạp toán học (tiêu biểu từ Thanh Hóa, Hà Nội, Nghệ An, An Giang, Hải Dương, Quảng Ngãi, Thừa Thiên – Huế, Hà Tây, Phú Thọ, Bạc Liêu, Hải Phòng, Đà Nẵng, Đắk Lắk, Bến Tre, TP. Hồ Chí Minh; riêng bạn Nguyễn Thị Kim Ngân, Bình Dương dùng phép quy nạp lùi cũng cho lời giải tốt).
2. Các bạn Nguyễn Văn Tiến (Quảng Ngãi), Nguyễn Xuân Đức, Nguyễn Hồ Xuân Minh Đức (Nghệ An), Cao Văn Duẩn (Nam Định), Chu Mạnh Dũng (Bắc Giang) và một số bạn khác đã tổng quát hóa bài toán với phép chứng minh tương tự.
3. Bạn Nguyễn Ngô Lâm, 8CT, Tô Hoàng, Hai Bà Trưng (Hà Nội) đã "bình luận" đúng: *"thực ra, đây chỉ là một bài toán về tính giá trị của biểu thức"*.

*LÊ THỐNG NHẤT*

## Bài T4/240
Cho $\triangle ABC$ vuông góc tại $A$, có $\widehat{B} = 20^\circ$. Kẻ phân giác trong $BI$. Vẽ góc $\widehat{ACH} = 30^\circ$ về phía trong tam giác ($H \in AB$). Tính góc $\widehat{CHI}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/244/figures/fig-02-t4-240.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/240: tam giác ABC vuông tại A, góc B bằng 20 độ">
  <figcaption>Hình minh họa lời giải Bài T4/240</figcaption>
</figure>

**Lời giải:**

Ta có $\widehat{ACB} = 90^\circ - \widehat{CBA} = 70^\circ \Rightarrow \widehat{HCB} = 40^\circ$.

Kẻ $CK$ là tia phân giác của $\widehat{HCB}$ ($K \in AB$), ta có $\widehat{HCK} = \widehat{KCB} = 20^\circ$.

$\triangle ACH$ có $\widehat{ACH} = 30^\circ$ nên $AH = \dfrac{CH}{2}$. Do đó:
$$\frac{AH}{HK} = \frac{1}{2}\cdot \frac{CH}{HK} = \frac{1}{2}\cdot \frac{CB}{BK}.$$

Kẻ $KM \perp CB$ tại $M$. Tam giác $CKB$ cân tại $K$ nên $CB = 2CM = 2BM$. Suy ra:
$$\frac{AH}{HK} = \frac{BM}{BK} = \frac{BA}{BC} \qquad (1)$$
(do $\triangle BMK \sim \triangle ABC$).

Mặt khác, do $BI$ là phân giác nên:
$$\frac{AI}{IC} = \frac{BA}{BC}. \qquad (2)$$

Từ $(1)$ và $(2)$ ta được $\dfrac{AH}{HK} = \dfrac{AI}{IC}$. Suy ra $IH \parallel CK$.

Do vậy $\widehat{CHI} = \widehat{HCK} = 20^\circ$.

*Nhận xét:* Bài này được các bạn giải theo nhiều cách; nhiều bạn ở Thái Nguyên, Phú Thọ, Vĩnh Phúc, Bắc Giang, Bắc Ninh, Quảng Ninh, Hưng Yên, Hải Phòng, Hà Tây, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Đà Nẵng, Quảng Ngãi, Bình Định, Khánh Hòa, Đồng Nai, TP. Hồ Chí Minh, Bến Tre có lời giải tốt.

*VŨ KIM THỦY*

## Bài T5/240
Cho tam giác $ABC$ trong đó $BC$ là cạnh lớn nhất. Một đường tròn $(O)$ tiếp xúc với $AB, AC$ tại các điểm tương ứng $M, N$ và có tâm $O$ nằm giữa $B, C$. Hạ đường cao $AH$. Chứng minh rằng trong các tam giác có hai đỉnh là $M, N$ và đỉnh thứ ba thuộc $BC$ thì tam giác $HMN$ có chu vi bé nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/244/figures/fig-02-t5-240.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/240: đường tròn tâm O trên BC tiếp xúc AB, AC tại M, N và đường cao AH">
  <figcaption>Hình minh họa lời giải Bài T5/240</figcaption>
</figure>

**Lời giải:**

Do $BC$ là cạnh lớn nhất nên các góc $B, C$ đều nhọn. Mà $OM, ON$ tương ứng vuông góc với $AB, AC$ (tính chất tiếp điểm) nên $M, N$ đều nằm trên các cạnh tương ứng $AB, AC$, tức là chúng nằm cùng phía đối với $BC$ $(1)$.

Do cùng nhìn $AO$ dưới một góc vuông nên $M, N, H$ thuộc đường tròn đường kính $AO$. Trong đường tròn này ta có $OM = ON$ nên $\operatorname{sđ}\overset{\frown}{AM} = 180^\circ - \operatorname{sđ}\overset{\frown}{OM} = 180^\circ - \operatorname{sđ}\overset{\frown}{ON} = \operatorname{sđ}\overset{\frown}{AN}$. Và ta có
$$\widehat{AHM} = \frac{1}{2}\operatorname{sđ}\overset{\frown}{AM} = \frac{1}{2}\operatorname{sđ}\overset{\frown}{AN} = \widehat{AHN},$$
suy ra $\widehat{BHM} = \widehat{CHN}$.

Lấy điểm $M'$ đối xứng với $M$ qua đường thẳng $BC$ $(2)$. Ta có $\widehat{BHM'} = \widehat{BHM} = \widehat{CHN}$. Mặt khác, kết hợp $(1)$ với $(2)$ ta có $HM'$ nằm khác phía với $HN$ đối với $BC$, nên suy ra $M', H, N$ thẳng hàng.

Do đó chu vi $\triangle HMN$ bằng $MN + M'N$ *(bản in gốc ghi $MN + M'M$, thực chất $HM + HN = HM' + HN = M'N$ nên chu vi bằng $MN + M'N$)*, trong khi đó với điểm $D$ (khác $H$) trên $BC$, ta có $MD + DN = M'D + DN > M'N$, nên chu vi $\triangle DMN$ lớn hơn chu vi $\triangle HMN$, suy ra điều phải chứng minh.

*Nhận xét:* Có 132 bài giải, tất cả đều giải đúng, duy có điều là phần lớn đều cho đương nhiên $HM, HM'$ nằm khác phía đối với $BC$ mà không nêu lí do tại sao. Lời giải tốt gồm có các bạn ở Nam Định, Bắc Giang, Hải Phòng, Đồng Nai, TP. Hồ Chí Minh, Thừa Thiên – Huế, Khánh Hòa, Hòa Bình.

*ĐẶNG VIỄN*

## Bài T6/240
Cho số nguyên dương $n$. Chứng minh rằng:
$$\frac{1}{C_{1997}^1} + \frac{1}{C_{1998}^2} + \cdots + \frac{1}{C_{1997+n}^{n+1}} < \frac{1}{1995}.$$

**Lời giải** *(của bạn Trần Đức Thuận, 11CT, PTNK Quảng Bình)*:

Ta có:
$$\begin{aligned}
\frac{1}{C_{1997+k}^{k+1}} &= \frac{1996!\,(k+1)!}{(1997+k)!} = \frac{1996!\,(k+1)!}{1995(1997+k)!}\big((1997+k) - (k+2)\big) \\
&= \frac{1996}{1995}\left[\frac{1995!\,(k+1)!}{(1996+k)!} - \frac{1995!\,(k+2)!}{(1997+k)!}\right] = \frac{1996}{1995}\left[\frac{1}{C_{1996+k}^{k+1}} - \frac{1}{C_{1997+k}^{k+2}}\right].
\end{aligned}$$

Lấy tổng từ $k = 0$ đến $n$:
$$\sum_{k=0}^n \frac{1}{C_{1997+k}^{k+1}} = \frac{1996}{1995}\left(\frac{1}{C_{1996}^1} - \frac{1}{C_{1997+n}^{n+2}}\right) < \frac{1996}{1995}\cdot \frac{1}{C_{1996}^1} = \frac{1}{1995}.$$

*Nhận xét:* Bài này có khá đông bạn tham gia giải và có nhiều cách giải. Cách giải trên của bạn Thuận là ngắn gọn và tự nhiên nhất. Nhiều bạn ở TP. Hồ Chí Minh, Đắk Lắk, Hà Tây, Thanh Hóa, Phú Thọ, Bến Tre, Khánh Hòa, Quảng Bình, Hải Phòng, Hà Tĩnh, Quảng Ngãi, ĐHSP Vinh, Bắc Giang có lời giải tốt. Nhiều bạn có nhận xét đúng rằng có thể thay số $1997$ bởi một số $m$ bất kỳ ($m > 2$) và ta có bất đẳng thức:
$$\frac{1}{C_m^1} + \frac{1}{C_{m+1}^2} + \cdots + \frac{1}{C_{m+n}^{n+1}} < \frac{1}{m - 2}.$$

*ĐẶNG HÙNG THẮNG*

## Bài T7/240
Xét dãy số thực $\{a_n\}$ thỏa mãn:
$$a_{n+1} = 3a_n^2 - 2 \quad \forall n \ge 1.$$
Tìm tất cả các số hữu tỉ $a_1$ mà tồn tại $m \ne n$ sao cho $a_m = a_n$.

**Lời giải:**

Với mỗi $n \ge 1$ đặt $b_n = 3a_n$. Khi đó, từ dãy $\{a_n\}$ ta có dãy $\{b_n\}$ được xác định bởi:
$$b_{n+1} = b_n^2 - 6 \quad \forall n \ge 1. \qquad (1)$$

Bài toán trở thành: Tìm tất cả $b_1 \in \mathbb{Q}$ mà $\exists m \ne n$ sao cho $b_m = b_n$.

Từ $(1)$ ta có:
$$b_{n+1} - b_n = (b_n - 3)(b_n + 2) \quad \forall n \ge 1.$$
Suy ra, nếu $|b_1| > 3$ thì $|b_1| < b_2 < b_3 < \cdots < b_n < b_{n+1} < \cdots$. Do đó, nếu $|b_1| > 3$ thì không tồn tại $m \ne n$ sao cho $b_m = b_n$.

Xét $|b_1| \le 3$. Nếu $b_1 \in \mathbb{Q}$ thì từ $(1)$ dễ thấy $b_n \in \mathbb{Q}\;\forall n \ge 1$. Với mỗi $n \ge 1$, viết $b_n$ dưới dạng tối giản $b_n = \dfrac{p_n}{q_n}$, trong đó $p_n, q_n \in \mathbb{Z}$, $q_n \ge 1$ và $(p_n, q_n) = 1$. Khi đó, nếu $\exists m \ne n$ sao cho $b_m = b_n$ thì phải có $q_m = q_n$ $(*)$.

Mặt khác, từ $(1)$ ta có:
$$b_{n+1} = \frac{p_{n+1}}{q_{n+1}} = \frac{p_n^2 - 6q_n^2}{q_n^2} \quad \forall n \ge 1. \qquad (2)$$

Vì $(p_n, q_n) = 1$ nên $(p_n^2 - 6q_n^2,\; q_n^2) = 1$. Kết hợp với $(2)$ và $(p_{n+1}, q_{n+1}) = 1$, suy ra $q_{n+1} = q_n^2\;\forall n \ge 1$. Dẫn tới $q_n = q_1^{2^{n-1}}\;\forall n \ge 1$.

Do đó: $(*) \Leftrightarrow q_1^{2^{m-1}} = q_1^{2^{n-1}} \Leftrightarrow q_1 = 1$ (vì $m \ne n$). Như vậy nếu $\exists m \ne n$ sao cho $b_m = b_n$ thì $b_1 \in \mathbb{Z}$. Suy ra $b_1 \in \{0,\; \pm 1,\; \pm 2,\; \pm 3\}$.

- Với $b_1 = 0$ thì $b_2 = -6 \Rightarrow b_3 = 30 > 3 \Rightarrow b_3 < b_4 < \cdots \Rightarrow \nexists m \ne n$ sao cho $b_m = b_n$.
- Với $b_1 = \pm 1$ thì $b_2 = -5 \Rightarrow b_3 = 19 > 3 \Rightarrow b_3 < b_4 < \cdots \Rightarrow \nexists m \ne n$ sao cho $b_m = b_n$.
- Với $b_1 = \pm 2$ thì $b_2 = -2 \Rightarrow b_3 = -2 = b_2$.
- Với $b_1 = \pm 3$ thì $b_2 = 3 \Rightarrow b_3 = 3 = b_2$.

Vậy, tóm lại, tất cả $b_1 \in \mathbb{Q}$ cần tìm là $b_1 = \pm 2,\; \pm 3$. Do đó, tất cả các giá trị $a_1 \in \mathbb{Q}$ cần tìm là:
$$a_1 \in \left\{\pm \frac{2}{3},\; \pm 1\right\}.$$

*Nhận xét:*
1. Đa số các bạn cho lời giải rườm rà, dài dòng; không ít bạn thiếu chính xác vì chưa xét hết các trường hợp có thể xảy ra.
2. Các bạn gửi lời giải tốt gồm các bạn từ Bắc Giang, Vĩnh Phúc, Hải Phòng, Thái Bình, Hà Nội, Hà Tây, Thanh Hóa, Nghệ An, Quảng Bình, Bình Định, Vĩnh Long, Đắk Lắk, ĐHQG Hà Nội, ĐHSP Vinh.

*NGUYỄN KHẮC MINH*

## Bài T8/240
Cho hàm số
$$f(x) = \begin{cases} \dfrac{\sin x}{x} & \text{với } 0 < x \le 1, \\ 1 & \text{với } x = 0. \end{cases}$$
Chứng minh bất đẳng thức:
$$\frac{17}{18} < \int_0^1 f(x)\,dx < \frac{1703}{1800}.$$

**Lời giải** *(của đa số các bạn)*:

Vì $\lim\limits_{x\to 0}\dfrac{\sin x}{x} = 1$ nên $f(x)$ là hàm số liên tục trong đoạn $[0, 1]$. Xét hàm số:
$$g(x) = x - \frac{x^3}{6} + \frac{x^5}{5!}.$$
Khi đó $g'(x) = 1 - \dfrac{x^2}{2} + \dfrac{x^4}{4!}$ và $g''(x) = -\left(x - \dfrac{x^3}{6}\right)$.

Ta chứng minh bất đẳng thức kép sau trong $(0, 1]$:
$$-g''(x) < \sin x < g(x). \qquad (*)$$

Xét hàm số $h(x) = \sin x - g(x)$ *(bản in gốc ký hiệu trùng $f(x)$)*. Khi đó:
- $h'(x) = \cos x - 1 + \dfrac{x^2}{2} - \dfrac{x^4}{4!}$,
- $h''(x) = -\sin x + x - \dfrac{x^3}{6} = -\sin x - g''(x)$,
- $h'''(x) = -\cos x + 1 - \dfrac{x^2}{2}$, với $h'''(0) = 0$,
- $h^{(4)}(x) = \sin x - x$, với $h^{(4)}(0) = 0$,
- $h^{(5)}(x) = \cos x - 1 < 0\;\forall x \in (0, 1]$.

Do đó $h^{(4)}(x) < h^{(4)}(0) = 0\;\forall x \in (0, 1] \Rightarrow h'''(x) < h'''(0) = 0\;\forall x \in (0, 1] \Rightarrow h''(x) < h''(0) = 0$, tức là $-g''(x) < \sin x$ (bất đẳng thức phía trái của $(*)$ được chứng minh).

Tiếp theo: $h'(x) < h'(0) = 0\;\forall x \in (0, 1]$. Do vậy $h(x) < h(0) = 0\;\forall x \in (0, 1]$, tức là $\sin x < g(x)$ (bất đẳng thức phía phải của $(*)$ được chứng minh). *(Lưu ý: bản in gốc in nhầm chiều dấu $>$ ở bước $h^{(4)} \Rightarrow h''' \Rightarrow h'' \Rightarrow h' \Rightarrow h$, thực chất tất cả đều mang dấu $<$.)*

Từ $(*)$ suy ra:
$$\int_0^1 \frac{x - \frac{x^3}{6}}{x}\,dx < \int_0^1 \frac{\sin x}{x}\,dx < \int_0^1 \frac{x - \frac{x^3}{6} + \frac{x^5}{5!}}{x}\,dx$$
$$\Leftrightarrow \int_0^1 \left(1 - \frac{x^2}{6}\right)dx < \int_0^1 \frac{\sin x}{x}\,dx < \int_0^1 \left(1 - \frac{x^2}{6} + \frac{x^4}{5!}\right)dx \Leftrightarrow \frac{17}{18} < \int_0^1 \frac{\sin x}{x}\,dx < \frac{1703}{1800}.$$

*Nhận xét:* Các bạn có lời giải đúng đến từ Hà Nội, Nam Định, Hưng Yên, Lâm Đồng, Hà Tây, Bà Rịa – Vũng Tàu, Bắc Giang, Hải Phòng, TP. Hồ Chí Minh, Đà Nẵng, Đồng Tháp, Nghệ An, Thanh Hóa, Hải Dương, Quảng Bình.

*NGUYỄN VĂN MẬU*

## Bài T9/240
Gọi $r$ và $R$ lần lượt là bán kính các đường tròn nội tiếp và ngoại tiếp một tam giác $ABC$ có độ dài các cạnh $a, b$ và $c$. Chứng minh rằng:
$$a^2 + b^2 + c^2 \le 8R^2 + 4r^2. \qquad (*)$$

**Lời giải:**

Bài toán này có nhiều cách giải và được nhiều bạn tham gia gửi lời giải đến tòa soạn. Có bạn sử dụng vectơ, nhưng đại đa số đã sử dụng phương pháp lượng giác. Sau đây xin giới thiệu lời giải lượng giác của các bạn Trần Nam Dũng (11T Phan Bội Châu, Nghệ An), Nguyễn Quốc Duy (11T PTTH Thăng Long, Lâm Đồng), Phạm Đăng Thái (10T Phan Bội Châu, Nghệ An), Phạm Dương Hiếu (11T Trần Phú, Hải Phòng), Phùng Đức Tuấn (12T PTTH chuyên Nguyễn Trãi, Hải Dương) và nhiều bạn khác.

Trong tam giác $ABC$ ta có:
$$a = 2R\sin A,\quad b = 2R\sin B,\quad c = 2R\sin C,$$
$$\sin^2 A + \sin^2 B + \sin^2 C = 2(1 + \cos A\cos B\cos C),$$
và $r = 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$. Thay vào $(*)$, ta thấy bất đẳng thức $(*)$ tương đương với:
$$\cos A\cos B\cos C \le 8\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2} = (1 - \cos A)(1 - \cos B)(1 - \cos C). \qquad (**)$$

- Nếu tam giác $ABC$ vuông hoặc tù thì $(**)$ hiển nhiên đúng.
- Nếu tam giác $ABC$ nhọn thì $\cos A\cos B\cos C > 0$. Đặt $x = \tan\dfrac{A}{2},\; y = \tan\dfrac{B}{2},\; z = \tan\dfrac{C}{2}$ ($x, y, z > 0$), thế thì:
  $$\cos A = \frac{1 - x^2}{1 + x^2},\quad \cos B = \frac{1 - y^2}{1 + y^2},\quad \cos C = \frac{1 - z^2}{1 + z^2},$$
  và do đó:
  $$(**) \Leftrightarrow \frac{2x}{1 - x^2}\cdot \frac{2y}{1 - y^2}\cdot \frac{2z}{1 - z^2} \ge \frac{1}{xyz} \Leftrightarrow \tan A\tan B\tan C \ge \cot\frac{A}{2}\cot\frac{B}{2}\cot\frac{C}{2}. \qquad (***)$$

Thật vậy, trong tam giác $ABC$ ta có các hệ thức sau:
$$\tan A\tan B\tan C = \tan A + \tan B + \tan C, \qquad (1)$$
$$\cot\frac{A}{2}\cot\frac{B}{2}\cot\frac{C}{2} = \cot\frac{A}{2} + \cot\frac{B}{2} + \cot\frac{C}{2}. \qquad (2)$$

Mặt khác, ta có:
$$\tan A + \tan B = \frac{2\sin(A + B)}{2\cos A\cos B} = \frac{2\sin C}{\cos(A - B) + \cos(A + B)} \ge \frac{2\sin C}{1 - \cos C} = 2\cot\frac{C}{2} \qquad (3)$$
và hai bất đẳng thức tương tự. Cộng vế đối vế các bất đẳng thức $(3)$ lại ta được:
$$\tan A + \tan B + \tan C \ge \cot\frac{A}{2} + \cot\frac{B}{2} + \cot\frac{C}{2}. \qquad (4)$$

Từ $(1), (2)$ và $(4)$ ta thu được $(***)$ và do đó được $(*)$ (đpcm). Dấu đẳng thức xảy ra khi và chỉ khi $\cos(A - B) = \cos(B - C) = \cos(C - A) = 1 \Leftrightarrow \triangle ABC$ đều.

*Nhận xét:*
1. Bạn Nguyễn Đức Mạnh (12A PTTH Cổ Loa, Đông Anh, Hà Nội) và một số bạn khác đã sử dụng kết quả bài toán T9/224:
   $$\frac{r}{R} + \frac{(a - b)^2 + (b - c)^2 + (c - a)^2}{16R^2} \le \frac{1}{2} \qquad (\text{i})$$
   và chứng minh hệ thức:
   $$2(ab + bc + ca) - (a^2 + b^2 + c^2) = 4(r^2 + 4Rr) \qquad (\text{ii})$$
   (bằng công thức $S = pr = \dfrac{abc}{4R}$ và công thức Hêrông $S^2 = p(p - a)(p - b)(p - c)$). Từ $(\text{i})$ ta được $16Rr + 2(a^2 + b^2 + c^2 - ab - bc - ca) \le 8R^2$ $(\text{i}')$; kết hợp với $(\text{ii})$ suy ra $(*)$.
2. Bạn Nguyễn Trung Kiên (12A2, THCB Lệ Thủy, Quảng Bình) đưa ra lời giải độc đáo, ngắn gọn kết hợp vectơ và lượng giác: với tâm $O$ đường tròn ngoại tiếp $\triangle ABC$, từ $\overrightarrow{BC}^2 + \overrightarrow{CA}^2 + \overrightarrow{AB}^2 = (\overrightarrow{OB} - \overrightarrow{OC})^2 + (\overrightarrow{OC} - \overrightarrow{OA})^2 + (\overrightarrow{OA} - \overrightarrow{OB})^2$ suy ra:
   $$a^2 + b^2 + c^2 = 6R^2 - 2R^2(\cos 2A + \cos 2B + \cos 2C) = 8R^2 - 2R^2(1 + \cos 2A + \cos 2B + \cos 2C).$$
   Vì vậy $(*) \Leftrightarrow R^2(1 + \cos 2A + \cos 2B + \cos 2C) + 2r^2 \ge 0$ $(\text{iii})$, điều này suy ra từ hai bất đẳng thức quen thuộc $R \ge 2r$ và $\cos 2A + \cos 2B + \cos 2C \ge -\dfrac{3}{2}$.

*NGUYỄN ĐĂNG PHÁT*

## Bài T10/240
Trong mặt phẳng tọa độ $Oxy$ cho elip $(\varepsilon)$ có phương trình:
$$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1 \qquad (a > b > 0).$$
Một dây cung $MN$ của elip thay đổi sao cho $\widehat{MON} = 90^\circ$.
1. Tìm các giá trị lớn nhất và nhỏ nhất của diện tích tam giác $OMN$.
2. Tìm quỹ tích hình chiếu vuông góc $H$ của điểm $O$ trên dây cung $MN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/244/figures/fig-02-t10-240.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T10/240: elip với dây cung MN thỏa góc MON bằng 90 độ và chân đường cao H">
  <figcaption>Hình minh họa lời giải Bài T10/240</figcaption>
</figure>

**Lời giải** *(Lê Minh Đức, 11A1, PTTH chuyên Yên Bái; Nguyễn Võ Huyền Dương, 10A3, PTTH chuyên Lê Quý Đôn, Đà Nẵng và một số bạn khác)*:

**1.** Đặt $(Ox, OM) = \alpha$, thế thì $(Ox, ON) = \alpha + \dfrac{\pi}{2}$ ($0 \le \alpha \le 2\pi$) và $\tan\alpha = k$ ($-\infty \le k \le +\infty$).

Trong hệ tọa độ $Oxy$ vuông góc, $y = kx$ và $y = -\dfrac{1}{k}x$ là phương trình của các đường thẳng $OM$ và $ON$. Vì $M$ và $N$ thuộc $(\varepsilon)$ nên ta được:
$$OM^2 = x_M^2 + y_M^2 = \frac{(1 + k^2)a^2b^2}{k^2a^2 + b^2}, \qquad ON^2 = \frac{(1 + k^2)a^2b^2}{k^2b^2 + a^2}.$$

Từ đó ta được:
$$\frac{1}{OM^2} + \frac{1}{ON^2} = \frac{1}{a^2} + \frac{1}{b^2} \quad (\text{không đổi}) \qquad (*)$$
và:
$$\frac{1}{OM^2\cdot ON^2} = \frac{1}{a^2b^2} + \frac{k^2}{(1 + k^2)^2}\cdot \frac{(a^2 - b^2)^2}{a^4b^4}. \qquad (1)$$

Đặt $f(k) = \dfrac{k^2}{(1 + k^2)^2}$, dễ thấy $0 \le f(k) \le \dfrac{1}{4}$ $(2)$ (suy từ $(1 - k)^2 = 1 + k^2 - 2k \ge 0$). Từ đó suy ra:
$$\frac{1}{a^2b^2} \le \frac{1}{OM^2\cdot ON^2} \le \left(\frac{a^2 + b^2}{2a^2b^2}\right)^2,$$
và do đó:
$$\frac{1}{2}ab \ge S(\triangle OMN) = \frac{1}{2}OM\cdot ON \ge \frac{a^2b^2}{a^2 + b^2}. \qquad (3)$$

Như vậy:
- $S(\triangle OMN)$ đạt $\max = \dfrac{ab}{2} \Leftrightarrow k = 0 \Leftrightarrow OM$ và $ON$ là các bán trục lớn và nhỏ của $(\varepsilon)$.
- $S(\triangle OMN)$ đạt $\min = \dfrac{a^2b^2}{a^2 + b^2} \Leftrightarrow k = \pm 1 \Leftrightarrow OM$ và $ON$ là phân giác của các góc vuông tạo bởi các trục tọa độ $x'Ox$ và $y'Oy$, cũng tức là dây cung $MN$ là một cạnh của hình vuông nội tiếp elip $(\varepsilon)$.

**2.** Vì $OH$ là đường cao hạ xuống cạnh huyền $MN$ của tam giác vuông $OMN$ nên ta có:
$$\frac{1}{OH^2} = \frac{1}{OM^2} + \frac{1}{ON^2} = \frac{1}{a^2} + \frac{1}{b^2} = \frac{a^2 + b^2}{a^2b^2} = \text{không đổi}.$$

Do đó $OH = \dfrac{ab}{\sqrt{a^2 + b^2}}$. Suy ra $H$ thuộc đường tròn $(\omega)$ tâm $O$, bán kính $\rho = \dfrac{ab}{\sqrt{a^2 + b^2}}$ và dây cung $MN$ luôn tiếp xúc với đường tròn $(\omega)$ nói trên. Có thể dễ dàng chứng minh phần đảo: nếu một dây cung $MN$ nào đó của elip $(\varepsilon)$ tiếp xúc với đường tròn $\omega(O, \rho)$ thì $OM \perp ON$. Ta đi đến kết luận:
$$\{H = OH \perp MN,\; M \text{ và } N \in (\varepsilon)\} = \text{Đường tròn } \omega(O, \rho).$$

*Nhận xét:*
1. Từ hệ thức $(*)$ suy ra $OM^2\cdot ON^2 = \min(\max) \Leftrightarrow OM^2 + ON^2 = MN^2 = \min(\max)$, cũng tức là $S(\triangle OMN) = \max(\min) \Leftrightarrow MN = \max(\min)$.
2. Bạn Phan Đăng Thái (10T, Phan Bội Châu, Nghệ An) và một số bạn khác tính $S(\triangle OMN)$ theo $a, b$ và góc $\alpha = (Ox, OM)$:
   $$OM^2 = \frac{a^2b^2}{a^2 - c^2\cos^2\alpha},\quad ON^2 = \frac{a^2b^2}{a^2 - c^2\cos^2\left(\alpha + \frac{\pi}{2}\right)} \quad (c^2 = a^2 - b^2),$$
   suy ra $4S^2(\triangle OMN) = \dfrac{4a^4b^4}{4a^2b^2 + (a^2 - b^2)^2\sin^2 2\alpha}$, dẫn đến cùng kết quả.
3. Một số bạn khảo sát hàm $F(k)$ cồng kềnh và đa số quên chứng minh phần đảo của bài toán quỹ tích.

*NGUYỄN ĐĂNG PHÁT*

## Bài L1/240
Vật $AB$ đặt trước một hệ ba thấu kính mỏng $O_1, O_2, O_3$ đồng trục. Số phóng đại $k$ của ảnh của $AB$ qua hệ không phụ thuộc vào vị trí của vật $AB$ trước kính $O_1$. Cho biết tiêu cự các kính $O_1, O_2$ và $O_3$ lần lượt là $f_1 = 30\text{ cm}$, $f_2 = 20\text{ cm}$ và $f_3 = 40\text{ cm}$, khoảng cách $O_1O_3$ là $60\text{ cm}$. Hãy xác định khoảng cách $O_1O_2$ và giá trị của $k$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/244/figures/fig-02-l1-240.svg' | relative_url }}" alt="Đường truyền tia sáng qua hệ ba thấu kính đồng trục O1, O2, O3">
  <figcaption>Sơ đồ đường truyền tia sáng qua hệ vô tiêu ba thấu kính</figcaption>
</figure>

**Hướng dẫn giải:**

Phần lớn các em đều giải bằng phương pháp thông thường: nêu sơ đồ tạo ảnh, tính $k$ (qua hệ) theo $d_1$ (vị trí $AB$ đối với $O_1$) và $l$ (khoảng cách $O_1O_2$), rồi tìm điều kiện để $k$ không phụ thuộc $d_1$. Để cho lời giải được gọn, có thể lập luận như sau:

Từ đỉnh $B$ của vật vẽ tia $BI$ song song với trục chính tới kính $O_1$; tia này bị khúc xạ thành tia $IK$ đi tới kính $O_2$; tia $IK$ bị khúc xạ qua $O_2$ thành tia $KM$ đi tới kính $O_3$ và qua $O_3$ ta có tia ló $MN$ đi qua ảnh $B'$ của $B$ tạo bởi hệ. Muốn ảnh $A'B'$ của $AB$ qua hệ có độ cao và chiều không phụ thuộc vào vị trí của $AB$ trước $O_1$ thì tia ló $MN$ phải song song với trục chính, nghĩa là hệ ba thấu kính đó phải là hệ vô tiêu.

Khi đó tia $BI$ song song với trục chính có thể coi là phát ra từ điểm sáng $S$ ở xa vô cực trên trục chính, và tia ló $MN$ song song với trục chính có thể coi là đi tới ảnh $S'$ của $S$ qua hệ nằm ở vô cực. Gọi $l$ là khoảng cách $O_1O_2$, thì khoảng cách $O_2O_3$ là $60 - l$ (với $0 < l < 60\text{ cm}$), ta có:
$$d_1 = \infty \Rightarrow d_1' = f_1 = 30\text{ cm} \Rightarrow d_2 = l - 30;$$
$$d_3' = \infty \Rightarrow d_3 = f_3 = 40\text{ cm} \Rightarrow d_2' = (60 - l) - 40 = 20 - l.$$

Từ đó:
$$f_2 = \frac{d_2 d_2'}{d_2 + d_2'} = 20 = \frac{(l - 30)(20 - l)}{-10},$$
giải ra ta được $l_1 = 10\text{ cm}$ và $l_2 = 40\text{ cm}$. Cả hai nghiệm đều chấp nhận được.

- Với $l_1 = 10\text{ cm}$, dựa vào hình vẽ thấy ngay ảnh ngược chiều với vật và có độ cao:
  $$\overline{O_3M} = 4\cdot \overline{O_2K} = 4\cdot \frac{2}{3}\overline{O_1I}, \quad \text{suy ra } k = -\frac{8}{3}.$$
- Tương tự, với $l_2 = 40\text{ cm}$ (bây giờ tia $IK$ qua $F_{1a}$, tia $KM$ có đường kéo dài qua $F_{3v}$), ta thu được ảnh ngược chiều với vật và $k = -\dfrac{2}{3}$.

*Nhận xét:* Các em có lời giải đúng và gọn đến từ Nghệ An, TP. Hồ Chí Minh, TP. Đà Nẵng, Phú Yên, Long An, Vĩnh Long, Vĩnh Phúc, Thái Bình, Cà Mau.

*MAI ANH*

## Bài L2/240
Xét một mạch điện như hình vẽ, trong đó:
$$C = C_1 = 2C_2 = \frac{100}{\pi}\,\mu\text{F};\qquad L = \frac{2}{\pi}\text{ H},\qquad R_1 = R_2 = 2R_3.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/244/figures/fig-02-l2-240-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện xoay chiều Bài L2/240">
  <figcaption>Sơ đồ mạch điện Bài L2/240</figcaption>
</figure>

Bỏ qua điện trở của ampe kế, dây nối và cuộn dây. Đặt vào hai đầu $AB$ một hiệu điện thế $u = U_0\sin 100\pi t\text{ (V)}$ thì ampe kế chỉ $0{,}5\text{ A}$ và độ lệch pha giữa $u$ và dòng điện qua tụ $C$ là $\pi/3$. Viết biểu thức của cường độ dòng điện qua tụ $C$ và hiệu điện thế hai đầu $AB$ theo thời gian.

**Hướng dẫn giải:**

Ta có $Z_{C2} = 200\,\Omega$; $Z_C = Z_{C1} = 100\,\Omega$; $Z_L = 200\,\Omega$. Gọi $Z_1$ là tổng trở nhánh trên $NC_1B$ và $\varphi_1$ là độ lệch pha giữa $i_1$ và $u_{NB}$:
$$Z_1 = \sqrt{R^2 + (Z_L - Z_{C1})^2}, \qquad \sin\varphi_1 = \frac{Z_L - Z_{C1}}{Z_1},$$
với $R$ là điện trở tương đương của $R_1, R_2, R_3$. Ta lại có:
$$I_1 = \frac{U_{NB}}{Z_1},\qquad I_2 = \frac{U_{NB}}{Z_{C2}} \qquad (1)$$
$$\Rightarrow U_{NB} = I_2\cdot Z_{C2} = 100\text{ V}. \qquad (2)$$

Vẽ giản đồ vectơ cho đoạn mạch $NB$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/244/figures/fig-02-l2-240-nb.svg' | relative_url }}" alt="Giản đồ vectơ cường độ dòng điện cho đoạn mạch NB">
  <figcaption>Giản đồ vectơ cho đoạn mạch $NB$</figcaption>
</figure>

Từ $\vec{I} = \vec{I}_1 + \vec{I}_2 \Rightarrow I^2 = I_1^2 + I_2^2 - 2I_1I_2\sin\varphi_1$ $(3)$. Thế $(1)$ vào $(3)$ và lưu ý rằng $2(Z_L - Z_{C1}) = Z_{C2}$, suy ra:
$$I^2 = \frac{U_{NB}^2}{Z_{C2}^2} \Rightarrow I = \frac{U_{NB}}{Z_{C2}} = 0{,}5\text{ A}.$$

Vẽ giản đồ vectơ cho đoạn mạch $AB$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/244/figures/fig-02-l2-240-ab.svg' | relative_url }}" alt="Giản đồ vectơ điện áp cho đoạn mạch AB">
  <figcaption>Giản đồ vectơ cho đoạn mạch $AB$</figcaption>
</figure>

Ta có $U_{AN} = I\cdot Z_C = 50\text{ V}$ và:
$$\sin\alpha = \frac{U_{AN}}{U_{NB}}\sin\left(\frac{\pi}{2} - \frac{\pi}{3}\right) \Rightarrow \sin\alpha = \frac{1}{4}$$
và $\sin\gamma = \sin(\alpha + 30^\circ) \approx 0{,}7$. Mặt khác:
$$U_{AB} = U_{NB}\frac{\sin\gamma}{\sin 30^\circ} \approx 140\text{ V}.$$

Từ đó:
$$i_C = 0{,}5\sqrt{2}\sin\left(100\pi t + \frac{\pi}{3}\right)\text{ (A)}, \qquad u = 140\sqrt{2}\sin 100\pi t\text{ (V)}.$$

Lưu ý rằng giả thiết $R_1 = R_2 = 2R_3$ là giả thiết giả, không cần sử dụng đến. Ngoài ra có thể kiểm tra được rằng $i_C$ sớm pha so với $u$.

*Nhận xét:* Các em có lời giải đúng và gọn: Trần Mai Sơn Hà (Quảng Bình), Đặng Thành Nam (Vĩnh Phúc), Hoàng Trường Sơn (TP. Đà Nẵng), Nguyễn Hiệp Đồng (Thái Bình).

*MAI ANH*
