---
layout: thtt_article
title: "Một bất đẳng thức mới trong tam giác"
slug: "06-mot-bat-dang-thuc-moi-trong-tam-giac"
section: "Học sinh tìm tòi"
author: "Nguyễn Thế Phương (12CT, ĐHSP1, Hà Nội)"
issue: 225
month: 3
year: 1996
magazine_pages: "15–16"
lang: vi
permalink: /thtt/225/06-mot-bat-dang-thuc-moi-trong-tam-giac/
---

Sau khi đọc bài báo «Mở rộng kết quả của Toricelli» (*Toán học và Tuổi trẻ* tháng 9/1994), tôi nhận thấy trong tam giác có một bất đẳng thức đáng chú ý.

**Định lí 1.** Cho tam giác $ABC$, $M$ là một điểm trong tam giác đó. Khi đó với mọi điểm $N$ ta có:

$$\sin\widehat{BMC} \cdot NA + \sin\widehat{CMA} \cdot NB + \sin\widehat{AMB} \cdot NC \ge \sin\widehat{BMC} \cdot MA + \sin\widehat{CMA} \cdot MB + \sin\widehat{AMB} \cdot MC.$$

Đẳng thức xảy ra khi và chỉ khi $N$ trùng với $M$.

Để bạn đọc tiện theo dõi, trước khi chứng minh định lí 1, tôi xin nhắc lại kết quả cơ bản mà bài báo nêu trên đã đạt được, xem như là bổ đề.

**Bổ đề.** Cho tam giác $ABC$ và ba số dương $x, y, z$.

*A — Giả sử $x, y, z$ không phải là độ dài ba cạnh của một tam giác nào đó.* Khi đó, nếu:

1. $y + z \le x$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $A$.
2. $z + x \le y$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $B$.
3. $x + y \le z$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $C$.

*B — Giả sử $x, y, z$ là độ dài ba cạnh của một tam giác nào đó.* Ta kí hiệu tam giác đó là $A'B'C'$ ($B'C' = x$, $C'A' = y$, $A'B' = z$). Khi đó, nếu:

1. $\max\{\widehat{A} + \widehat{A'},\; \widehat{B} + \widehat{B'},\; \widehat{C} + \widehat{C'}\} < 180^\circ$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi:
   $$\begin{cases} \widehat{BMC} = 180^\circ - \widehat{A'} \\ \widehat{CMA} = 180^\circ - \widehat{B'} \\ \widehat{AMB} = 180^\circ - \widehat{C'}. \end{cases}$$
2. $\widehat{A} + \widehat{A'} \ge 180^\circ$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $A$.
3. $\widehat{B} + \widehat{B'} \ge 180^\circ$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $B$.
4. $\widehat{C} + \widehat{C'} \ge 180^\circ$ thì $(xMA + yMB + zMC)$ nhỏ nhất khi $M$ trùng $C$.

Nào, bây giờ chúng ta chứng minh định lí 1.

Qua $A, B, C$ kẻ các đường thẳng $a, b, c$ theo thứ tự vuông góc với $AM, BM, CM$ (hình 1). Đặt $\{A'\} = b \cap c$, $\{B'\} = c \cap a$, $\{C'\} = a \cap b$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/225/figures/fig-06-h1.svg' | relative_url }}" alt="Hình 1: Tam giác A'B'C' dựng từ các đường thẳng qua A, B, C vuông góc với AM, BM, CM">
  <figcaption>Hình 1</figcaption>
</figure>

Ta thấy:

$$\begin{cases}
\widehat{BMC} = 180^\circ - \widehat{B'A'C'} \\
\widehat{CMA} = 180^\circ - \widehat{C'B'A'} \\
\widehat{AMB} = 180^\circ - \widehat{A'C'B'}.
\end{cases}$$

Vậy theo bổ đề trên ta có:

$$B'C' \cdot NA + C'A' \cdot NB + A'B' \cdot NC \ge B'C' \cdot MA + C'A' \cdot MB + A'B' \cdot MC. \tag{1}$$

Đẳng thức xảy ra khi và chỉ khi $N$ trùng $M$.

Áp dụng định lí hàm số sin cho tam giác $A'B'C'$ ta có:

$$\frac{B'C'}{\sin\widehat{B'A'C'}} = \frac{C'A'}{\sin\widehat{C'B'A'}} = \frac{A'B'}{\sin\widehat{A'C'B'}}.$$

Suy ra:

$$\frac{B'C'}{\sin\widehat{BMC}} = \frac{C'A'}{\sin\widehat{CMA}} = \frac{A'B'}{\sin\widehat{AMB}}. \tag{2}$$

Từ (1) và (2) suy ra:

$$\sin\widehat{BMC} \cdot NA + \sin\widehat{CMA} \cdot NB + \sin\widehat{AMB} \cdot NC \ge \sin\widehat{BMC} \cdot MA + \sin\widehat{CMA} \cdot MB + \sin\widehat{AMB} \cdot MC.$$

Đẳng thức xảy ra khi và chỉ khi $N$ trùng $M$.

Định lí 1 khá sâu sắc. Những ví dụ sau chứng minh điều đó.

## Bài toán 1

**Đề bài.** Cho tam giác $ABC$. Chứng minh rằng:

$$\cos\frac{A}{2} \cdot m_a + \cos\frac{B}{2} \cdot m_b + \cos\frac{C}{2} \cdot m_c \ge \frac{3}{4}(a + b + c).$$

*Giải.* Gọi $I$ là tâm đường tròn nội tiếp, $G$ là trọng tâm tam giác $ABC$; $M, N, P$ theo thứ tự là tiếp điểm của đường tròn nội tiếp với các cạnh $BC, CA, AB$ (hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/225/figures/fig-06-h2.svg' | relative_url }}" alt="Hình 2: Đường tròn nội tiếp (I) tiếp xúc các cạnh BC, CA, AB tại M, N, P">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có:

$$\begin{cases}
\sin\widehat{BIC} = \sin\left(90^\circ + \dfrac{A}{2}\right) = \cos\dfrac{A}{2} \\
\sin\widehat{CIA} = \sin\left(90^\circ + \dfrac{B}{2}\right) = \cos\dfrac{B}{2} \\
\sin\widehat{AIB} = \sin\left(90^\circ + \dfrac{C}{2}\right) = \cos\dfrac{C}{2}.
\end{cases}$$

Vậy theo định lí 1:

$$\cos\frac{A}{2} \cdot GA + \cos\frac{B}{2} \cdot GB + \cos\frac{C}{2} \cdot GC \ge \cos\frac{A}{2} \cdot IA + \cos\frac{B}{2} \cdot IB + \cos\frac{C}{2} \cdot IC$$

$$\implies \frac{2}{3}\left(\cos\frac{A}{2} \cdot m_a + \cos\frac{B}{2} \cdot m_b + \cos\frac{C}{2} \cdot m_c\right) \ge AN + BP + CM = \frac{a + b + c}{2}$$

$$\implies \cos\frac{A}{2} \cdot m_a + \cos\frac{B}{2} \cdot m_b + \cos\frac{C}{2} \cdot m_c \ge \frac{3}{4}(a + b + c).$$

Đẳng thức xảy ra $\iff G = I \iff$ tam giác $ABC$ đều.

Bài toán 1 rất khó. Nó là sự mở rộng thực sự của bất đẳng thức quen biết:

$$m_a + m_b + m_c > \frac{3}{4}(a + b + c).$$

## Bài toán 2

**Đề bài.** Cho tam giác nhọn $ABC$, các điểm $X, Y, Z$ theo thứ tự thuộc các cạnh $BC, CA, AB$. Chứng minh rằng:

$$2(YZ\cos A + ZX\cos B + XY\cos C) \ge BC\cos A + CA\cos B + AB\cos C.$$

*Giải.* Giả sử $(O_1, R_1)$, $(O_2, R_2)$, $(O_3, R_3)$ là đường tròn ngoại tiếp các tam giác $AYZ$, $BZX$, $CXY$. Dễ thấy ba đường tròn này cùng đi qua một điểm. Ta kí hiệu điểm đó là $T$ (hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/225/figures/fig-06-h3.svg' | relative_url }}" alt="Hình 3: Ba đường tròn ngoại tiếp AYZ, BZX, CXY đồng quy tại điểm T">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $(O, R)$ là đường tròn ngoại tiếp tam giác $ABC$. Nhờ định lí hàm số sin và định lí 1 ta có:

$$\begin{aligned}
2(YZ\cos A + ZX\cos B + XY\cos C) &= 4(R_1\sin A\cos A + R_2\sin B\cos B + R_3\sin C\cos C) \\
&= 2(R_1\sin 2A + R_2\sin 2B + R_3\sin 2C) \\
&\ge TA\sin 2A + TB\sin 2B + TC\sin 2C \\
&= TA\sin\widehat{BOC} + TB\sin\widehat{COA} + TC\sin\widehat{AOB} \\
&\ge OA\sin\widehat{BOC} + OB\sin\widehat{COA} + OC\sin\widehat{AOB} \\
&= R\sin 2A + R\sin 2B + R\sin 2C \\
&= BC\cos A + CA\cos B + AB\cos C.
\end{aligned}$$

Đẳng thức xảy ra $\iff \begin{cases} TA = 2R_1 \\ TB = 2R_2 \\ TC = 2R_3 \\ T \equiv O \end{cases} \iff X, Y, Z$ theo thứ tự là trung điểm các cạnh $BC, CA, AB$.

Tôi đã tìm thấy bài toán 2 trong một tài liệu toán sơ cấp nước ngoài. Nhưng chỉ đến khi phát hiện ra định lí 1 tôi mới giải được nó.

Bài toán sau đây khá quen thuộc, tuy nhiên lời giải đưa ra ở đây khác hẳn với lời giải thông thường nhờ phép đối xứng trục.

## Bài toán 3

**Đề bài.** Cho tam giác nhọn $ABC$, các điểm $X, Y, Z$ theo thứ tự thay đổi trên các cạnh $BC, CA, AB$. Tìm vị trí của $X, Y, Z$ để chu vi tam giác $XYZ$ nhỏ nhất.

*Giải.* Gọi $(O_1, R_1)$, $(O_2, R_2)$, $(O_3, R_3)$ là đường tròn ngoại tiếp các tam giác $AYZ$, $BZX$, $CXY$. Dễ thấy các đường tròn trên cùng đi qua một điểm. Ta kí hiệu điểm đó là $T$ (hình 3). Gọi $H$ là trực tâm tam giác $ABC$ (hình 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/225/figures/fig-06-h4.svg' | relative_url }}" alt="Hình 4: Trực tâm H và tam giác trực giao XYZ của tam giác nhọn ABC">
  <figcaption>Hình 4</figcaption>
</figure>

Nhờ định lí hàm số sin và định lí 1, ta có:

$$\begin{aligned}
XY + YZ + ZX &= 2R_1\sin A + 2R_2\sin B + 2R_3\sin C \\
&\ge TA\sin A + TB\sin B + TC\sin C \\
&= TA\sin(180^\circ - A) + TB\sin(180^\circ - B) + TC\sin(180^\circ - C) \\
&= TA\sin\widehat{BHC} + TB\sin\widehat{CHA} + TC\sin\widehat{AHB} \\
&\ge HA\sin\widehat{BHC} + HB\sin\widehat{CHA} + HC\sin\widehat{AHB}.
\end{aligned}$$

Dễ dàng chứng minh rằng:

$$HA\sin\widehat{BHC} + HB\sin\widehat{CHA} + HC\sin\widehat{AHB} = 4R\sin A\sin B\sin C.$$

Vậy $XY + YZ + ZX \ge 4R\sin A\sin B\sin C$.

Đẳng thức xảy ra $\iff \begin{cases} TA = 2R_1 \\ TB = 2R_2 \\ TC = 2R_3 \\ T = H \end{cases} \iff X, Y, Z$ theo thứ tự là chân các đường cao hạ từ $A, B, C$ của tam giác $ABC$ (hình 4).

Bài toán 3 đã được giải quyết. Kết luận cụ thể xin dành cho bạn đọc.

## Bài tập tự luyện

Ngoài ba bài toán trên, nhờ định lí 1 ta còn có thể giải được nhiều bài toán khác. Xin nêu ra đây một vài bài xem như bài tập:

1. Cho tam giác $ABC$. Chứng minh rằng:
   $$\frac{m_a}{\sin\dfrac{A}{2}} + \frac{m_b}{\sin\dfrac{B}{2}} + \frac{m_c}{\sin\dfrac{C}{2}} \ge \frac{a^2 + b^2 + c^2}{2r}.$$
2. Cho tam giác $ABC$. Chứng minh rằng:
   $$(b + c)a \cdot l_a + (c + a)b \cdot l_b + (a + b)c \cdot l_c \ge 4(a + b + c)S(ABC).$$
3. Cho tam giác $ABC$, $X, Y, Z$ theo thứ tự thuộc các cạnh $BC, CA, AB$. Chứng minh rằng:
   $$\frac{YZ}{\sin\dfrac{A}{2}} + \frac{ZX}{\sin\dfrac{B}{2}} + \frac{XY}{\sin\dfrac{C}{2}} \ge a + b + c.$$

Để kết thúc, xin chân thành cảm ơn thầy Nguyễn Minh Hà đã tận tình động viên, giúp đỡ tôi hoàn thành bài viết này.

*NGUYỄN THẾ PHƯƠNG (12CT, ĐHSP1, Hà Nội)*
