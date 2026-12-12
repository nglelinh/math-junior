---
layout: thtt_article
title: "Giải bài kỳ trước (Các bài của Số 473)"
slug: 09-giai-bai-ky-truoc-473
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 477
month: "03"
year: 2017
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/477/09-giai-bai-ky-truoc-473/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/477/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/473
*Tìm hai chữ số tận cùng của hiệu $2^{9^{2016}} - 2^{9^{1945}}$.*

**Lời giải.**
- Ta thấy $(20k + 1)(20h + 1) = 20(20kh + k + h) + 1 = 20m + 1$ nên $(20k + 1)^n = 20r + 1$ với $k, h, m, n, r \in \mathbb{N}^*$. Do $9^2 = 81 = 20k + 1$ nên $9^{2016} = 81^{1008} = (20k + 1)^{1008} = 20m + 1$ và $9^{1945} = 9 \cdot 81^{972} = 9(20k + 1)^{972} = 9(20n + 1) = 20r + 9$.
- Từ $2^{20} = 1024^2 = (1000 + 24)^2 = 100k + 76$ và $(100k + 76)(100h + 76) = 100m + 76$ nên $2^{20n} = 100r + 76$. Từ đó:
  $$2^{9^{2016}} = 2^{20m + 1} = 2(100t + 76) = 100s + 52,$$
  $$2^{9^{1945}} = 2^{20r + 9} = 512(100x + 76) = 100z + 12.$$
- Suy ra $2^{9^{2016}} - 2^{9^{1945}} = 100(s - z) + 40$. Vậy hai chữ số tận cùng là $40$. $\square$

*Nhận xét (Việt Hải).* Xét số dư của $2^{20n + r}$ khi chia cho $100$ gọn hơn nhiều so với $2^{100n + r}$. Các bạn có lời giải tốt đến từ Phú Thọ, Nghệ An và Quảng Ngãi.

## Bài T2/473
*Tìm số tự nhiên $n$ thỏa mãn $n^4 + 8n^3 + 19n^2 - 33n - 90 = 0$.*

**Lời giải.**
- **Cách 1:** Phân tích vế trái thành nhân tử:
  $$(n - 2)(n^3 + 10n^2 + 39n + 45) = 0.$$
  Vì $n \in \mathbb{N}$ nên $n^3 + 10n^2 + 39n + 45 > 0$, suy ra $n = 2$.
- **Cách 2:** Viết lại phương trình thành $n(n^3 + 8n^2 + 19n - 33) = 90 \ (*)$. Nếu $n$ lẻ thì vế trái lẻ, vô lý. Vậy $n$ chẵn và là ước của $90$, tức $n \in \{2; 6; 10; 18; 30; 90\}$. Thử $n = 2$ thỏa mãn; với $n > 2$ thì $n^3 + 8n^2 + 19n - 33 > 45$ nên $n(n^3 + 8n^2 + 19n - 33) > 90$, loại. Vậy $n = 2$ là giá trị duy nhất. $\square$

*Nhận xét (Nguyễn Xuân Bình).* Ngoài hai cách trên, có thể viết $(n^4 + 8n^3 - 90) + n(19n - 33) = 0$ để chặn $n < 3$. Tuyên dương các bạn có lời giải tốt từ Sơn La, Vĩnh Phúc, Phú Thọ, Thanh Hóa, Nghệ An, Quảng Ngãi, Phú Yên và Cần Thơ.

## Bài T3/473
*Tìm tất cả các số nguyên dương $x, y$ sao cho $A = x^2 + y^2 + \dfrac{x^2y^2}{(x + y)^2}$ là số chính phương.*

**Lời giải.** Ta có:
$$A = (x + y)^2 - 2(x + y)\cdot\frac{xy}{x + y} + \left(\frac{xy}{x + y}\right)^2 = \left(x + y - \frac{xy}{x + y}\right)^2.$$
Để $A$ là số chính phương, ta cần $\dfrac{xy}{x + y} = k \in \mathbb{N}^* \Leftrightarrow xy = k(x + y) \ (1) \Leftrightarrow (x - k)(y - k) = k^2 \ (2)$.

Vì $x, y, k \in \mathbb{N}^*$ nên $x > k, y > k$. Gọi $d = \gcd(x - k, y - k)$, suy ra $d \mid x, d \mid y, d \mid k$. Đặt $x = dx', y = dy', k = dk'$. Thay vào $(2)$ được $(x' - k')(y' - k') = k'^2 \ (3)$ với $\gcd(x' - k', y' - k') = 1$. Do đó tồn tại $m, n \in \mathbb{N}^*$ sao cho $x' - k' = m^2,\ y' - k' = n^2,\ k' = mn$, suy ra:
$$\begin{cases} x = dm^2 + dmn \\ y = dn^2 + dmn \end{cases} \qquad (m, n, d \in \mathbb{N}^*).$$

Ngược lại, với công thức trên thì $\dfrac{xy}{x + y} = dmn$ nên $A = \left(d(m + n)^2 - dmn\right)^2$ là số chính phương. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc).* Nhiều bạn dừng ở $(2)$ mà chưa tìm công thức tường minh. Tuyên dương các bạn THCS Lâm Thao (Phú Thọ).

## Bài T4/473
*Cho tam giác $ABC$ nhọn với hai đường cao $BE$ và $CK$. Gọi $R$ và $S$ thứ tự là hình chiếu của $K$ trên $BC$ và $BE$; $P$ và $Q$ thứ tự là hình chiếu của $E$ trên $BC$ và $CK$. Chứng minh các đường thẳng $RS, PQ$ và $EK$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/477/figures/hinh-04-t4-473.svg' | relative_url }}" alt="Hình vẽ Bài T4/473">
  <figcaption>Hình vẽ Bài T4/473</figcaption>
</figure>

**Lời giải.** Hạ $EI \perp AB$ tại $I$. Dễ thấy $KQEI$ là hình chữ nhật và các tứ giác $PCEQ, BCEK$ nội tiếp. Ta có:
- $\widehat{PQC} = \widehat{PEC}$ (tứ giác $PCEQ$ nội tiếp),
- $\widehat{PEC} = \widehat{CBE}$ (cùng phụ với $\widehat{BCA}$),
- $\widehat{CBE} = \widehat{CKE}$ (tứ giác $BCEK$ nội tiếp),
- $\widehat{CKE} = \widehat{KQI}$ ($KQEI$ là hình chữ nhật).

Suy ra $\widehat{PQC} = \widehat{KQI}$, do đó $P, Q, I$ thẳng hàng. Vì $QI$ là đường chéo hình chữ nhật $KQEI$ nên $PQ$ đi qua trung điểm của $KE$. Tương tự, $RS$ đi qua trung điểm của $KE$. Vậy $RS, PQ$ và $EK$ đồng quy tại trung điểm của đoạn $EK$. $\square$

*Nhận xét (Nguyễn Thanh Hồng).* Nhiều bạn có lời giải tốt từ Nghệ An, Vĩnh Phúc, Phú Thọ, Phú Yên và Sơn La.

## Bài T5/473
*Giải hệ phương trình:*
$$\begin{cases} 5x^2 + 2y^2 + z^2 = 2 & (1) \\ xy + yz + zx = 1 & (2) \end{cases}$$

**Lời giải.**
- **Cách 1:** Từ $(1)$ và $(2)$ suy ra $5x^2 + 2y^2 + z^2 = 2(xy + yz + zx) \Leftrightarrow [z - (x + y)]^2 + (2x - y)^2 = 0 \Leftrightarrow y = 2x,\ z = 3x$. Thay vào $(1)$ được $22x^2 = 2 \Leftrightarrow x = \pm\dfrac{1}{\sqrt{11}}$.
  Hệ có hai nghiệm: $\left(\dfrac{1}{\sqrt{11}}; \dfrac{2}{\sqrt{11}}; \dfrac{3}{\sqrt{11}}\right)$ và $\left(-\dfrac{1}{\sqrt{11}}; -\dfrac{2}{\sqrt{11}}; -\dfrac{3}{\sqrt{11}}\right)$.
- **Cách 2:** Tách $5x^2 + 2y^2 + z^2 = \left(2x^2 + \frac{1}{2}y^2\right) + \left(\frac{3}{2}y^2 + \frac{2}{3}z^2\right) + \left(\frac{1}{3}z^2 + 3x^2\right) \ge 2|xy| + 2|yz| + 2|zx| \ge 2(xy + yz + zx)$. Dấu bằng khi $y = 2x,\ z = 3x$. $\square$

*Nhận xét (Trần Hữu Nam).* Lưu ý khi dùng Cách 2 cần xét điều kiện $xy, yz, zx \ge 0$ để dấu bằng xảy ra. Tuyên dương các bạn có lời giải tốt từ Hà Nội, Phú Thọ, Vĩnh Phúc, Nghệ An, Sơn La, Vĩnh Long, Phú Yên và Vũng Tàu.

## Bài T6/473
*Tìm số nguyên $m$ để phương trình $x^3 + (m + 1)x^2 - (2m - 1)x - (2m^2 + m + 4) = 0$ có nghiệm nguyên.*

**Lời giải.** Phương trình tương đương với:
$$(x + m + 1)(x^2 - 2m + 1) = 5.$$
Vì $x, m \in \mathbb{Z}$ và $5$ là số nguyên tố nên ta xét 4 trường hợp:
- TH1: $x + m + 1 = 1,\ x^2 - 2m + 1 = 5 \Rightarrow x^2 + 2x - 4 = 0$ (loại).
- TH2: $x + m + 1 = 5,\ x^2 - 2m + 1 = 1 \Rightarrow x^2 + 2x - 8 = 0 \Rightarrow (x; m) \in \{(2; 2), (-4; 8)\}$ (thỏa mãn).
- TH3: $x + m + 1 = -1,\ x^2 - 2m + 1 = -5 \Rightarrow (x + 1)^2 = -9$ (vô nghiệm).
- TH4: $x + m + 1 = -5,\ x^2 - 2m + 1 = -1 \Rightarrow (x + 1)^2 = -13$ (vô nghiệm).

Vậy $m = 2$ và $m = 8$. $\square$

*Nhận xét (Nguyễn Anh Dũng).* Cách giải trên chỉ cần kiến thức THCS. Tuyên dương các bạn từ Thanh Hóa, Phú Thọ, Hà Nam, Sơn La, Thừa Thiên Huế, Nghệ An, Quảng Trị, Quảng Nam, Bến Tre, Nam Định, Bình Phước và Bắc Giang.

## Bài T7/473
*Cho $x, y, z$ là ba số thực thỏa mãn hệ thức $\begin{cases} x + z - yz = 1 \\ y - 3z + xz = 1 \end{cases} \ (1)$. Tìm giá trị lớn nhất, giá trị nhỏ nhất của biểu thức $T = x^2 + y^2$.*

**Lời giải.**
- **Cách 1:** Viết lại $(1)$ thành $z(1 - y) = 1 - x \ (2)$ và $z(x - 3) = 1 - y \ (3)$.
  - Nếu $y = 1 \Rightarrow x = 1, z = 0 \Rightarrow T = 2$.
  - Nếu $x = 3 \Rightarrow y = 1$, không thỏa $(1)$.
  - Nếu $x \neq 3, y \neq 1$: $\dfrac{1 - x}{1 - y} = \dfrac{1 - y}{x - 3} \Rightarrow x^2 + y^2 + 4 = 4x + 2y \ (4)$. Theo BĐT Bunyakovsky: $4x + 2y \le 2\sqrt{5(x^2 + y^2)} \ (5)$. Từ $(4)$ và $(5)$ suy ra $\sqrt{5} - 1 \le \sqrt{x^2 + y^2} \le \sqrt{5} + 1$, hay $6 - 2\sqrt{5} \le T \le 6 + 2\sqrt{5}$.
  - $\max T = 6 + 2\sqrt{5}$ khi $(x; y) = \pm\left(\dfrac{10 + 2\sqrt{5}}{5}; \dfrac{5 + \sqrt{5}}{5}\right)$.
  - $\min T = 6 - 2\sqrt{5}$ khi $(x; y) = \pm\left(\dfrac{10 - 2\sqrt{5}}{5}; \dfrac{5 - \sqrt{5}}{5}\right)$.
- **Cách 2:** Giải hệ tuyến tính theo $x, y$: $x = \dfrac{3z^2 + 1}{z^2 + 1},\ y = \dfrac{z^2 + 2z + 1}{z^2 + 1}$, suy ra $T = x^2 + y^2 = \dfrac{10z^2 + 4z + 2}{z^2 + 1}$, đưa về xét tam thức bậc hai theo $z$. $\square$

*Nhận xét (Nguyễn Văn Mậu).* Nhiều bạn giải đúng bằng tọa độ hoặc lượng giác từ Bắc Ninh, Bến Tre, Bình Phước, Cà Mau, Đồng Tháp, Hải Dương, Hưng Yên, Khánh Hòa, Lâm Đồng, Long An, Nghệ An, Phú Thọ, Quảng Nam, Quảng Ngãi, Quảng Trị, Sơn La, Tiền Giang, Thanh Hóa, Thừa Thiên Huế, Vĩnh Long và Vĩnh Phúc.

## Bài T8/473
*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Đường tròn bàng tiếp góc $A$ có tâm $I$ tiếp xúc với $AB, AC$ lần lượt tại $D$ và $E$. $OI$ cắt $DE$ tại $A'$. Các điểm $B', C'$ được xác định tương tự như điểm $A'$. Chứng minh rằng $AA', BB', CC'$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/477/figures/hinh-05-t8-473.svg' | relative_url }}" alt="Hình vẽ Bài T8/473">
  <figcaption>Hình vẽ Bài T8/473</figcaption>
</figure>

**Lời giải.** Đặt $BC = a, AC = b, AB = c, p = \dfrac{a + b + c}{2}$. Gọi $M, N, P, Q$ thứ tự là hình chiếu của $O$ trên $AB, AC, ID, IE$. Ta có:
$$\frac{S_{ADA'}}{S_{AEA'}} = \frac{AD \cdot AA' \sin\widehat{DAA'}}{AE \cdot AA' \sin\widehat{EAA'}} = \frac{\sin\widehat{DAA'}}{\sin\widehat{EAA'}} = \frac{DA'}{EA'} \quad (1)$$
Tương tự: $\dfrac{\sin\widehat{DIA'}}{\sin\widehat{EIA'}} = \dfrac{DA'}{EA'} \quad (2)$.

Mặt khác:
$$\frac{\sin\widehat{DIA'}}{\sin\widehat{EIA'}} = \frac{OP}{OI} : \frac{OQ}{OI} = \frac{OP}{OQ} = \frac{MD}{NE} = \frac{p - \frac{c}{2}}{p - \frac{b}{2}} = \frac{a + b}{a + c} \quad (3)$$
Từ $(1), (2), (3)$ suy ra $\dfrac{\sin\widehat{BAA'}}{\sin\widehat{CAA'}} = \dfrac{a + b}{a + c}$. Tương tự $\dfrac{\sin\widehat{ACC'}}{\sin\widehat{BCC'}} = \dfrac{c + a}{c + b}$ và $\dfrac{\sin\widehat{CBB'}}{\sin\widehat{ABB'}} = \dfrac{b + c}{b + a}$. Nhân ba đẳng thức được tích bằng $1$. Theo định lý Ceva dạng lượng giác, $AA', BB', CC'$ đồng quy. $\square$

*Nhận xét (Hồ Quang Vinh).* Tuyên dương các bạn có lời giải tốt từ Sơn La, Vĩnh Phúc, Nghệ An và Thừa Thiên Huế.

## Bài T9/473
*Giả sử $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 1$. Chứng minh rằng $a^b b^c c^a \le ab + bc + ca$.*

**Lời giải.** Xét hàm số $f(x) = \ln x \ (x > 0)$ có $f''(x) = -\dfrac{1}{x^2} < 0$ nên $f$ lõm trên $(0, +\infty)$. Áp dụng BĐT Jensen với $a + b + c = 1$:
$$a\ln x + b\ln y + c\ln z \le \ln(ax + by + cz) \Rightarrow x^a y^b z^c \le ax + by + cz,\quad \forall x, y, z > 0.$$
Chọn $x = c, y = a, z = b$ ta có $a^b b^c c^a \le ab + bc + ca$. Đẳng thức xảy ra $\Leftrightarrow a = b = c = \dfrac{1}{3}$. $\square$

*Nhận xét (Đặng Hùng Thắng).* Cũng có thể dùng $e^{x-1} \ge x$ hoặc BĐT Cauchy suy rộng. Tuyên dương các bạn từ Thừa Thiên Huế, Quảng Nam, Nghệ An, Quảng Ngãi và Lâm Đồng.

## Bài T10/473
*Chứng minh rằng tồn tại vô hạn các số nguyên dương $n$ sao cho $n^2 + 1$ có một ước nguyên tố $p > 2n + \sqrt{10n}$.*

**Lời giải.** Xét số nguyên tố $p$ dạng $8k + 1$ (có vô số số như vậy). Phương trình $x^2 \equiv -1 \pmod p$ có đúng hai nghiệm nguyên dương $n < m$ với $n + m = p$, suy ra $p \mid n^2 + 1$ và $n < \dfrac{p}{2}$.

Đặt $n = \dfrac{p - 1}{2} - r$ ($r \in \mathbb{N}$), thay vào $x^2 \equiv -1 \pmod p$ được $(2r + 1)^2 + 4 \equiv 0 \pmod p$. Vì $(2r + 1)^2 + 4 \equiv 5 \pmod 8$ và $p \equiv 1 \pmod 8$, đặt $(2r + 1)^2 + 4 = pq$ thì $q \equiv 5 \pmod 8 \Rightarrow q \ge 5$, suy ra $r \ge \dfrac{\sqrt{5p - 4} - 1}{2}$.

Đặt $x = \sqrt{5p - 4} \ge 0 \Rightarrow p = \dfrac{x^2 + 4}{5},\ r \ge \dfrac{x - 1}{2}$, nên $n \le \dfrac{1}{2}(p - x)$. Thay $p = \dfrac{x^2 + 4}{5}$ thu được $x^2 - 5x - 10n + 4 \ge 0 \Rightarrow x \ge \dfrac{5 + \sqrt{40n + 9}}{2}$. Do đó:
$$p \ge 2n + x \ge 2n + \frac{5 + \sqrt{40n + 9}}{2} > 2n + \sqrt{10n}.$$

Xây dựng dãy số nguyên tố $p_i \equiv 1 \pmod 8$ với $p_1 = 17$ và $p_{i+1} > n_i^2$. Vì $p_{i+1} \le n_{i+1}^2 + 1$ (hoặc $p_{i+1} \mid n_{i+1}^2 + 1$) nên $n_i < n_{i+1}$, chứng tỏ có vô hạn $n$ thỏa mãn. $\square$

*Nhận xét (Vũ Đình Hòa).* Tất cả các bạn gửi bài đều quên lập luận có vô hạn giá trị $n$ khác nhau. Tuyên dương các bạn có lời giải tương đối hoàn chỉnh từ Nghệ An, Nam Định, Quảng Nam và Thanh Hóa.

## Bài T11/473
*Với hai số nguyên dương bất kỳ $n, p$, tìm số các hàm số $f: \{1, 2, 3, \dots, n\} \to \{-p, -p + 1, \dots, p\}$ thỏa mãn tính chất $|f(i) - f(j)| \le p$ với $i, j \in \{1, 2, \dots, n\}$.*

**Lời giải.** Với mỗi $m \in \{-p, -p + 1, \dots, p\}$, kí hiệu $t_m$ là số hàm thỏa mãn đề bài và $\min_{1 \le i \le n} f(i) = m$. Đặt $a_m = \min\{m + p, p\}$. Ta có:
$$t_m = (a_m - m + 1)^n - (a_m - m)^n = \begin{cases} (p + 1)^n - p^n & \text{nếu } m \le 0 \\ (p - m + 1)^n - (p - m)^n & \text{nếu } m > 0 \end{cases}.$$

Bởi vậy số hàm số thỏa mãn bài toán là:
$$\sum_{m=-p}^{p} t_m = (p + 1)\left((p + 1)^n - p^n\right) + \sum_{m=1}^{p}\left((p - m + 1)^n - (p - m)^n\right) = (p + 1)^{n+1} - p^{n+1}.$$

*Nhận xét (Nguyễn Minh Đức).* Rất tiếc không có bạn học sinh nào giải đúng bài toán này.

## Bài T12/473
*Cho tam giác không vuông $ABC$, $O, H$ thứ tự là tâm đường tròn ngoại tiếp và trực tâm tam giác $ABC$. $M$ là điểm bất kỳ trên $(O)$ ($M$ khác $A, B, C$); $N$ là điểm đối xứng của $M$ qua $BC$; $P$ là giao điểm thứ hai của $AM$ và đường tròn ngoại tiếp tam giác $OMN$. Chứng minh $HN$ đi qua trực tâm của tam giác $AOP$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/477/figures/hinh-06-t12-473.svg' | relative_url }}" alt="Hình vẽ Bài T12/473">
  <figcaption>Hình vẽ Bài T12/473</figcaption>
</figure>

**Lời giải.** Gọi $K$ là trực tâm $\triangle AOP$; $L$ là giao điểm thứ hai của $AH$ và $(O)$. Sử dụng góc định hướng theo modulo $\pi$:
$$(KP, KO) \equiv (AO, AP) \equiv (AO, AM) \equiv (MA, MO) \equiv (MP, MO) \pmod \pi.$$
Vì $M, N, P, O$ đồng viên nên $K, M, N, O$ cũng đồng viên. Do đó:
$$(NK, NM) \equiv (OK, OM) \equiv \frac{1}{2}(\overrightarrow{OA}, \overrightarrow{OM}) \equiv (LA, LM) \equiv (LH, LM) \equiv (NH, NM) \pmod \pi$$
(vì $HNML$ là hình thang cân). Suy ra $HN$ đi qua $K$ (đpcm). $\square$

*Nhận xét (Nguyễn Minh Hà).* Đa số các bạn chưa dùng góc định hướng để tránh phụ thuộc hình vẽ. Tuyên dương các bạn từ Sơn La, Vĩnh Phúc, Nam Định, Nghệ An, Hà Tĩnh, Thừa Thiên Huế, Đồng Nai và Long An.

## Bài L1/473
*Một cuộn cảm có lõi sắt được mắc vào nguồn điện xoay chiều $u(t) = U_0 \cos\omega t$, độ tự cảm $L$ và điện trở thuần $R = 10^3\omega L$. Sau một chu kì, tổn hao từ trễ ở lõi sắt toả nhiệt lượng tỉ lệ thuận với năng lượng từ trường cực đại với hệ số $k = 2\pi \cdot 10^{-3}$. Tính công suất tiêu thụ trung bình của cuộn dây.*

**Lời giải.** Dòng điện cực đại $I_0 = \dfrac{U_0}{\sqrt{R^2 + Z_L^2}}$. Trong một chu kì $T = \dfrac{2\pi}{\omega}$:
- Nhiệt lượng tỏa ra trên $R$: $Q_R = \left(\dfrac{I_0}{\sqrt{2}}\right)^2 RT = \dfrac{U_0^2 RT}{2(R^2 + Z_L^2)}$.
- Nhiệt lượng tỏa ra trong lõi sắt: $Q_{LS} = k\dfrac{L}{2}I_0^2 = \dfrac{kLU_0^2}{2(R^2 + Z_L^2)}$.

Công suất tỏa nhiệt trung bình:
$$\mathcal{P} = \frac{Q_R + Q_{LS}}{T} = \frac{U_0^2}{2(R^2 + Z_L^2)}\left(R + \frac{kL}{T}\right) = \frac{U_0^2 \cdot \omega L}{2\omega^2 L^2(10^6 + 1)}(10^3 + 10^{-3}) = \frac{U_0^2}{2 \cdot 10^3 \omega L}. \qquad \square$$

*Nhận xét (Đinh Thị Thái Quỳnh).* Không có bạn nào giải đúng hoàn toàn; duy nhất bạn Trần Thị Trang (12 Lý, THPT chuyên Lê Hồng Phong, TP. Nam Định) có hướng giải đúng.

## Bài L2/473
*Một mol khí lý tưởng biến đổi trạng thái theo chu trình biểu diễn trên đồ thị $P - V$ (hình vẽ). Biết trong chu trình có hai trạng thái có cùng nhiệt độ thấp nhất $T_{\min}$ và trạng thái có nhiệt độ cao nhất $T_{\max} = 2T_{\min}$. Chứng tỏ trong chu trình có 3 trạng thái có nhiệt độ bằng nhau và xác định các thông số ở 3 trạng thái đó (theo $P_0$ và $V_0$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/477/figures/hinh-07-l2-473-pv.svg' | relative_url }}" alt="Đồ thị P-V Bài L2/473">
  <figcaption>Đồ thị $P - V$ Bài L2/473</figcaption>
</figure>

**Lời giải.** Hai trạng thái có nhiệt độ thấp nhất là $(1)$ và $(3)$: $T_{\min} = T_0 = \dfrac{P_0 V_0}{R}$. Trạng thái $(2)$ có $T_{\max} = 2T_0$. Trong quá trình $(3)-(1)$:
$$p = -\frac{p_0}{2V_0}V + \frac{3}{2}p_0 \quad (1)$$
Kết hợp với $pV = RT$ ta được:
$$T = \frac{1}{R}\left(-\frac{p_0}{2V_0}V^2 + \frac{3}{2}p_0 V\right) \quad (2)$$
Từ $(2)$ suy ra nhiệt độ lớn nhất trong quá trình $(3)-(1)$ là $T_{\max 31} = \dfrac{9}{8}\dfrac{p_0 V_0}{R} = \dfrac{9}{8}T_0 = T_x$.

Vậy trong 3 quá trình có 3 trạng thái có cùng nhiệt độ $T_x$, với các thông số $(p; V)$ lần lượt là:
$$\left(p_0; \frac{9}{8}V_0\right);\qquad \left(\frac{9}{16}p_0; 2V_0\right);\qquad \left(\frac{3}{4}p_0; \frac{3}{2}V_0\right). \qquad \square$$

*Nhận xét (Nguyễn Xuân Quang).* Rất tiếc không có bạn nào có lời giải đúng hoàn toàn.
