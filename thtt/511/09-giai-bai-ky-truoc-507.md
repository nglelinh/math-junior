---
layout: thtt_article
title: "Giải bài kỳ trước (T1/507 – T12/507, L1/507 – L2/507)"
slug: 09-giai-bai-ky-truoc-507
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 511
month: "01"
year: 2020
magazine_pages: "24–32"
pages: [26, 27, 28, 29, 30, 31, 32, 33, 34]
lang: vi
permalink: /thtt/511/09-giai-bai-ky-truoc-507/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước">
</figure>

## Bài T1/507 (Lớp 6)

*Tồn tại hay không số tự nhiên $n$ sao cho tổng $1 + 2 + 3 + \dots + n$ có chữ số tận cùng là $2, 4, 7$ hoặc $9$?*

**Lời giải.** Gọi chữ số tận cùng của tổng $T = 1 + 2 + 3 + \dots + n$ là $t$, tức là $T = 10x + t$ với $x, t$ là các số tự nhiên và $0 \le t \le 9$.

*Nhận xét 1.* Giả sử các số $n$ và $m$ có chữ số tận cùng tương ứng là $a$ và $b$, tức là $n = 10k + a$ và $m = 10h + b$ ($a, b, k, h \in \mathbb{N}, 0 \le a, b \le 9$) thì:
- Tổng $n + m$ và tổng $a + b$ có chữ số tận cùng giống nhau vì $n + m - (a + b) = 10(k + h) \;\vdots\; 10$.
- Tích $nm$ và tích $ab$ có chữ số tận cùng giống nhau vì $nm - ab = 10(10kh + ha + kb) \;\vdots\; 10$.

*Nhận xét 2.* $T = 1 + 2 + 3 + \dots + n = \dfrac{n(n + 1)}{2}$. Thật vậy, $2T = 1 + n + 2 + (n - 1) + \dots + (n - 1) + 2 + n + 1 = n(n + 1) \Rightarrow T = \dfrac{n(n + 1)}{2}$.

Nếu $n$ có chữ số tận cùng là $0, 1, 2, 3, 4, 5, 6, 7, 8, 9$ thì $n + 1$ tương ứng có chữ số tận cùng là $1, 2, 3, 4, 5, 6, 7, 8, 9, 0$. Khi đó theo nhận xét 1, số $n(n + 1)$ chỉ có chữ số tận cùng là $0, 2$ hoặc $6$ $(*)$. Như vậy nếu $T = \dfrac{n(n + 1)}{2}$ có chữ số tận cùng là $2, 4, 7$ hoặc $9$ thì $n(n + 1)$ có chữ số tận cùng là $4$ hoặc $8$, trái với $(*)$. Vậy không tồn tại số tự nhiên $n$ thỏa mãn.

*Nhận xét:* Các bạn có lời giải đúng đến từ Vĩnh Phúc, Hà Nội, Nghệ An, Hà Tĩnh, Quảng Trị, Quảng Ngãi, Sóc Trăng. — **Nguyễn Việt Hải**

## Bài T2/507 (Lớp 7)

*Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$). Trên cạnh $AC$ lấy điểm $E$, trên cạnh $BC$ lấy điểm $F$ sao cho $EF \perp BC$ và $EF = FB$. Gọi $D$ là điểm thuộc cạnh $AC$ sao cho $AD = AB$. Chứng minh rằng tam giác $EFD$ cân.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-22-t2-507.svg' | relative_url }}" alt="Tam giác vuông ABC và các điểm D, E, F, H, I cho Bài T2/507">
<figcaption>Hình vẽ Bài T2/507.</figcaption>
</figure>

**Lời giải** *(Của bạn Nguyễn Anh Thư, 7A1, THCS Kế An, huyện Kế Sách, Sóc Trăng)*. Kẻ $FI \perp AB$ tại $I$, $FH \perp AC$ tại $H$. Ta có $AC \perp AB$ ($\triangle ABC$ vuông tại $A$) $\Rightarrow FI \parallel AC \Rightarrow \widehat{BFI} = \widehat{C}$ (hai góc đồng vị).

Mà $\widehat{EFH} = \widehat{C}$ (cùng phụ với $\widehat{HFC}$), nên $\widehat{BFI} = \widehat{EFH}$. Xét $\triangle IBF$ và $\triangle HEF$ có $BF = EF$ (giả thiết), $\widehat{BFI} = \widehat{EFH}$, $\widehat{FIB} = \widehat{FHE} = 90^\circ$ $\Rightarrow \triangle IBF = \triangle HEF$ (cạnh huyền – góc nhọn) $\Rightarrow FI = FH \Rightarrow AF$ là tia phân giác của $\widehat{BAC}$.

Khi đó $\triangle ABF = \triangle ADF$ (c.g.c) $\Rightarrow FB = FD$. Lại có $BF = EF$ (giả thiết) $\Rightarrow FD = EF$. Vậy $\triangle EFD$ cân tại $F$.

*Nhận xét:* Nhiều bạn học sinh đến từ Phú Thọ, Hà Nội, Hưng Yên, Nghệ An có lời giải tốt. — **Nguyễn Thị Thùy Linh**

## Bài T3/507

*Tìm nghiệm nguyên dương của phương trình: $1 + 5^x = 2^y + 5 \cdot 2^z \quad (1)$.*

**Lời giải.** Do $x, y, z$ là các số nguyên dương nên $(1 + 5^x)$ chia $5$ dư $1$ và $5 \cdot 2^z \;\vdots\; 5$. Từ (1) suy ra $2^y$ chia $5$ dư $1$, do đó $y \;\vdots\; 4$. Đặt $y = 4k$ ($k \in \mathbb{N}^*$).

Lại có $(1 + 5^x)$ chia $4$ dư $2$ và $2^{4k} \;\vdots\; 4$ nên từ (1) suy ra $5 \cdot 2^z$ chia $4$ dư $2$, do đó $z = 1$. Thay $y = 4k$ và $z = 1$ vào (1), ta được:

$$1 + 5^x = 2^{4k} + 10 \Leftrightarrow 5^x = 16^k + 9 \quad (2).$$

Do $16^k$ chia $3$ dư $1$, $9 \;\vdots\; 3$, nên từ (2) suy ra $5^x$ chia $3$ dư $1$. Do đó $x$ là số chẵn, đặt $x = 2q$ ($q \in \mathbb{N}^*$). Thay vào (2) ta được:

$$25^q = 16^k + 9 \Leftrightarrow (5^q + 4^k)(5^q - 4^k) = 9 \quad (3).$$

Do $k, q \in \mathbb{N}^*$ nên $5^q + 4^k > 5^q - 4^k$. Từ (3) suy ra:

$$\begin{cases} 5^q - 4^k = 1 \\ 5^q + 4^k = 9 \end{cases} \Leftrightarrow \begin{cases} 5^q = 5 \\ 4^k = 4 \end{cases} \Leftrightarrow \begin{cases} q = 1 \\ k = 1 \end{cases}$$

Do đó $x = 2, y = 4$. Vậy PT (1) có nghiệm nguyên dương duy nhất $(x, y, z) = (2, 4, 1)$.

*Nhận xét:* Tuyên dương các bạn có lời giải tốt đến từ Hà Nội, Phú Thọ, Nghệ An, Sóc Trăng. — **Phạm Thị Bạch Ngọc**

## Bài T4/507

*Cho tam giác $ABC$ nhọn. Về phía ngoài tam giác $ABC$, vẽ hai tam giác đều $ABD$ và $ACE$. Trên các cạnh $AD, CE, CB$ lần lượt lấy các điểm $M, N, F$ sao cho $\dfrac{AM}{AD} = \dfrac{CN}{CE} = \dfrac{CF}{CB} = \dfrac{1}{3}$. So sánh độ dài hai đoạn thẳng $MN$ và $EF$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-23-t4-507.svg' | relative_url }}" alt="Tam giác ABC với hai tam giác đều ABD, ACE cho Bài T4/507">
<figcaption>Hình vẽ Bài T4/507.</figcaption>
</figure>

**Lời giải.** Trên cạnh $AC$ lấy điểm $I$ sao cho $\dfrac{CI}{CA} = \dfrac{1}{3}$. Ta có $\dfrac{CI}{CA} = \dfrac{CF}{CB} = \dfrac{1}{3}$ và góc $\widehat{C}$ chung nên $\triangle CAB \backsim \triangle CIF$ (c.g.c), do đó $\dfrac{IF}{AB} = \dfrac{1}{3} \Rightarrow \dfrac{IF}{AD} = \dfrac{1}{3} \Rightarrow IF = AM$.

Lại có $CI = CN$, từ đó suy ra $\triangle CAN = \triangle CEI$ (c.g.c), nên $AN = IE$. Từ $\triangle CAN = \triangle CEI$ ta có $\widehat{CAN} = \widehat{CEI}$, suy ra $\widehat{DAB} + \widehat{CAN} = 60^\circ + \widehat{CAN} = \widehat{ICE} + \widehat{IEC} = \widehat{AIE}$.

Gọi $H$ là trung điểm của $AC$, khi đó $\widehat{EHC} = 90^\circ$, mà $\dfrac{CI}{CA} = \dfrac{1}{3}$ nên $I$ thuộc đoạn $HC$, dẫn đến $\widehat{CIE} > 90^\circ$. Suy ra $\widehat{MAB} + \widehat{CAN} < \widehat{CIE}$. Hơn nữa, $\triangle CAB \backsim \triangle CIF$ nên $\widehat{BAC} = \widehat{FIC}$. Vậy:

$$\widehat{MAN} = \widehat{MAB} + \widehat{CAN} + \widehat{BAC} < \widehat{CIE} + \widehat{FIC} = \widehat{FIE}.$$

Hai tam giác $AMN$ và $IEF$ có $AM = IF$, $AN = IE$ và $\widehat{MAN} < \widehat{FIE} \Rightarrow MN < EF$.

*Nhận xét:* Các bạn có lời giải tốt đến từ Nghệ An, Phú Thọ, Hà Nội, Vĩnh Phúc. — **Nguyễn Thanh Hồng**

## Bài T5/507

*Cho các số thực $x \ge 0, y \ge 0, z \ge 0$ thỏa mãn $\max\{x; y; z\} \ge 1$. Chứng minh rằng:*

$$x^3 + y^3 + z^3 + (x + y + z - 1)^2 \ge 1 + 3xyz.$$

**Lời giải.** Không mất tính tổng quát có thể giả sử $x = \max\{x, y, z\} \ge 1$. Lưu ý $x + y + z > 0$ và sử dụng hệ thức quen thuộc $x^3 + y^3 + z^3 - 3xyz = (x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx)$, ta được bất đẳng thức phải chứng minh tương đương với:

$$(x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx) + (x + y + z)^2 - 2(x + y + z) \ge 0$$

$$\Leftrightarrow (x^2 + y^2 + z^2 - xy - yz - zx) + (x + y + z) - 2 \ge 0 \quad (\text{chia hai vế cho } x + y + z)$$

$$\Leftrightarrow (x^2 + y^2 + 1 - 2xy - 2x + 2y) + (x^2 + z^2 + 1 - 2xz - 2x + 2z) + (y^2 + z^2 - 2yz) + 6x - 6 \ge 0$$

$$\Leftrightarrow (x - y - 1)^2 + (x - z - 1)^2 + (y - z)^2 + 6(x - 1) \ge 0.$$

Vế trái là tổng của các số hạng không âm nên bất đẳng thức đúng. Dấu đẳng thức xảy ra khi và chỉ khi $x = 1, y = 0, z = 0$ và các hoán vị của chúng.

*Nhận xét:* Các bạn có lời giải tốt đến từ Quảng Trị, Vĩnh Phúc, Sóc Trăng, Phú Thọ, Hà Nội. — **Nguyễn Anh Dũng**

## Bài T6/507

*Giải hệ phương trình:*

$$\begin{cases} x^3 + x + 2 = 8y^3 - 6xy + 2y \\ \sqrt{x^2 - 2y + 2} + 2\sqrt[4]{x^3(5 - 4y)} = 2y^2 - x + 2 \end{cases}$$

**Lời giải** *(Của hầu hết các bạn)*. PT đầu của hệ cho ta $x^3 - 8y^3 + 6xy + 1 + x - 2y + 1 = 0$. Bằng biến đổi đơn giản, ta có:

$$0 = (x - 2y + 1)(x^2 + 4y^2 + 2xy - x + 2y + 2).$$

Dễ thấy rằng $0 < x^2 + 4y^2 + 2xy - x + 2y + 2 = \dfrac{1}{2}(x + 2y)^2 + \dfrac{1}{2}(x - 1)^2 + 2\left(y + \dfrac{1}{2}\right)^2 + 1$. Từ đó $x - 2y + 1 = 0$ hay $2y = x + 1$. Thay $2y = x + 1$ vào PT thứ hai, ta thu được:

$$\sqrt{x^2 - x + 1} + 2\sqrt[4]{x^3(3 - 2x)} = \frac{(x + 1)^2}{2} - x + 2 = \frac{1}{2}(x^2 + 5).$$

Vế trái cho ta ĐKXĐ là $0 \le x \le \dfrac{3}{2}$, và khi áp dụng bất đẳng thức Cauchy vào các căn của vế trái, ta có:

$$\sqrt{x^2 - x + 1} + 2\sqrt[4]{x^3(3 - 2x)} \le \frac{1}{2}\left[(x^2 - x + 1) + 1\right] + \frac{1}{2}\left[x + x + x + (3 - 2x)\right] = \frac{1}{2}(x^2 + 5).$$

Suy ra các bất đẳng thức Cauchy phải xảy ra dấu bằng. Vậy $x = 1$ và $y = 1$. Thử lại hệ PT thấy $x = y = 1$ là nghiệm duy nhất của hệ đã cho.

*Nhận xét:* Rất đông các bạn học sinh trên cả nước gửi lời giải đúng. — **Vũ Đình Hòa**

## Bài T7/507

*Cho đa thức $P(x) = x^n + x^{n-1} + a_{n-2}x^{n-2} + \dots + a_1 x + a_0$ có $n$ nghiệm thực $x_1, x_2, \dots, x_n$ đôi một phân biệt. Chứng minh rằng:*

$$\frac{x_1^n}{P'(x_1)} + \frac{x_2^n}{P'(x_2)} + \dots + \frac{x_n^n}{P'(x_n)} = -1.$$

**Lời giải.** Do $x_1, x_2, \dots, x_n$ là các nghiệm nên $P(x) = (x - x_1)(x - x_2)\dots(x - x_n)$. Ta có:

$$P'(x) = (x - x_2)\dots(x - x_n) + (x - x_1)(x - x_3)\dots(x - x_n) + \dots + (x - x_1)\dots(x - x_{n-1})$$

$$\Rightarrow A = \sum_{k=1}^n \frac{x_k^n}{P'(x_k)} = \sum_{k=1}^n \frac{x_k^n}{\prod_{j \ne k}(x_k - x_j)}.$$

Xét đa thức:

$$f(x) = \sum_{k=1}^n x_k^n \frac{\prod_{j \ne k}(x - x_j)}{\prod_{j \ne k}(x_k - x_j)} - x^n + (x - x_1)(x - x_2)\dots(x - x_n).$$

Ta có $f(x_1) = f(x_2) = \dots = f(x_n) = 0$ và $\deg f(x) \le n - 1$. Do đó $f(x) \equiv 0$. Hệ số bậc $n - 1$ của $f(x)$ là $A - (x_1 + x_2 + \dots + x_n) = 0$. Theo hệ thức Viète, $x_1 + x_2 + \dots + x_n = -1$. Vậy $A = -1$.

*Nhận xét:* Chỉ có ba bạn giải được bài này: Lê Ngọc Hoa (Vĩnh Phúc), Lâm Khánh Hòa (Sóc Trăng), Nguyễn Nhật Hào (Đồng Tháp). — **Trần Hữu Nam**

## Bài T8/507

*Giả sử mặt cầu nội tiếp tứ diện $A_1A_2A_3A_4$ tiếp xúc với các mặt đối diện với đỉnh $A_i$ tương ứng tại $B_i$ ($i = 1, 2, 3, 4$). Chứng minh rằng tứ diện $B_1B_2B_3B_4$ là tứ diện gần đều (tứ diện có các cạnh đối diện bằng nhau) khi và chỉ khi tứ diện $A_1A_2A_3A_4$ là gần đều.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-24-t8-507.svg' | relative_url }}" alt="Tứ diện A1A2A3A4 và tứ diện tiếp điểm B1B2B3B4 cho Bài T8/507">
<figcaption>Hình vẽ Bài T8/507.</figcaption>
</figure>

**Lời giải.** Lưu ý rằng tứ diện $X_1X_2X_3X_4$ là tứ diện gần đều khi và chỉ khi tâm $O$ của mặt cầu ngoại tiếp tứ diện cũng là trọng tâm của tứ diện đó, nghĩa là $\sum_{i=1}^4 \overrightarrow{OX_i} = \vec{0}$.

Gọi $I$ là tâm mặt cầu nội tiếp $A_1A_2A_3A_4$ thì $I$ là tâm mặt cầu ngoại tiếp $B_1B_2B_3B_4$. Từ đó tứ diện $B_1B_2B_3B_4$ gần đều khi và chỉ khi $\sum_{i=1}^4 \overrightarrow{IB_i} = \vec{0}$ (1). Gọi $S_i$ là diện tích mặt đối diện đỉnh $A_i$ ($i = 1, 2, 3, 4$). Do $\overrightarrow{IB_i}$ vuông góc với mặt đối diện đỉnh $A_i$ và $|\overrightarrow{IB_1}| = |\overrightarrow{IB_2}| = |\overrightarrow{IB_3}| = |\overrightarrow{IB_4}|$ nên theo định lý Con Nhím ta có $\sum_{i=1}^4 S_i \overrightarrow{IB_i} = \vec{0}$ (2).

Từ (1) và (2) suy ra tứ diện $B_1B_2B_3B_4$ gần đều khi và chỉ khi $S_1 = S_2 = S_3 = S_4 \Leftrightarrow$ tứ diện $A_1A_2A_3A_4$ là tứ diện gần đều.

*Nhận xét:* Rất tiếc không có bạn nào gửi lời giải cho bài toán trên. — **Hồ Quang Vinh**

## Bài T9/507

*Với $x$ là số thực, tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức:*

$$P = \frac{(2x^2 + 5x + 5)^2}{(x + 1)^4 + 1}.$$

**Lời giải.** Đặt $a = x + 1$, ta có:

$$P = \frac{(2(x + 1)^2 + (x + 1) + 2)^2}{(x + 1)^4 + 1} = \frac{(2a^2 + a + 2)^2}{a^4 + 1}.$$

*Giá trị lớn nhất:* Áp dụng bất đẳng thức Cauchy cho hai số thực không âm ta có:

$$P = \frac{2(2a^2 + a + 2)^2}{a^4 + 1 + (a^4 + 1)} \le \frac{2\left(2(a^2 + 1) + \dfrac{a^2 + 1}{2}\right)^2}{a^4 + 1 + 2a^2} = \frac{\dfrac{25}{2}(a^2 + 1)^2}{(a^2 + 1)^2} = \frac{25}{2}.$$

Dấu bằng xảy ra $\Leftrightarrow a = 1 \Leftrightarrow x = 0$.

*Giá trị nhỏ nhất:* Biến đổi $P = \dfrac{4a^4 + 4a^3 + 9a^2 + 4a + 4}{a^4 + 1} = 4 + \dfrac{4a^3 + 9a^2 + 4a}{a^4 + 1}$. Nếu $a = 0$ thì $P = 4$. Xét $a \ne 0$, đặt $b = a + \dfrac{1}{a}$, ta có:

$$P = 4 + \frac{4b + 9}{b^2 - 2} = 3\frac{1}{2} + \left(\frac{1}{2} + \frac{4b + 9}{b^2 - 2}\right) = 3\frac{1}{2} + \frac{(b + 4)^2}{2(b^2 - 2)} \ge 3\frac{1}{2}$$

(chú ý $2(b^2 - 2) = 2\left(a^2 + \dfrac{1}{a^2}\right) > 0$). Dấu bằng xảy ra $\Leftrightarrow b + 4 = 0 \Leftrightarrow a^2 + 4a + 1 = 0 \Leftrightarrow a = -2 \pm \sqrt{3} \Leftrightarrow x = -3 \pm \sqrt{3}$.

Vậy giá trị lớn nhất của $P$ là $12\dfrac{1}{2}$ và giá trị nhỏ nhất của $P$ là $3\dfrac{1}{2}$.

*Nhận xét:* Nhiều bạn học sinh gửi lời giải đúng. — **Nguyễn Minh Đức**

## Bài T10/507

*Tìm tất cả các số nguyên tố $p$ và hai số nguyên dương $a, b$ sao cho $p^a + p^b$ là số chính phương.*

**Lời giải** *(Của bạn Phạm Gia Khiêm, 10A1, THPT chuyên Vĩnh Phúc, Vĩnh Phúc)*. Giả sử $p^a + p^b = A = c^2$.
- *TH1:* $a = b \Rightarrow 2p^a = c^2 \Rightarrow c = 2c_1 \Rightarrow p^a = 2c_1^2$. Vậy $p = 2, c^2 = 2^{a+1} \Rightarrow a + 1 = 2k \Rightarrow a = b = 2k - 1$.
- *TH2:* $a \ne b$. Không giảm tính tổng quát, giả sử $a > b$. Ta có $p^a + p^b = p^b(p^{a-b} + 1)$. Vì $(p^b, p^{a-b} + 1) = 1$ nên $p^b = c_1^2$ và $p^{a-b} + 1 = c_2^2$ ($c = c_1 c_2$). Vậy $b = 2k$. Từ đó:

$$c_2^2 - 1 = p^{a-b} \Rightarrow (c_2 - 1)(c_2 + 1) = p^{a-b} \Leftrightarrow \begin{cases} c_2 + 1 = p^u \\ c_2 - 1 = p^v \end{cases} \quad (u > v \ge 0;\; u + v = a - b)$$

$$\Rightarrow p^u - p^v = 2 \Rightarrow p^v(p^{u-v} - 1) = 2 \Rightarrow \left[\begin{array}{l} p^v = 2 \\ p^v = 1 \end{array}\right.$$

  i) Nếu $p^v = 2 \Rightarrow p = 2, v = 1, p^{u-v} = 2 \Rightarrow u - v = 1 \Rightarrow u = 2$. Vậy $a - b = u + v = 3 \Rightarrow a = 2k + 3; b = 2k$.
  ii) Nếu $p^v = 1$ thì $v = 0 \Rightarrow p^{u-v} - 1 = 2 \Rightarrow p = 3, u = 1$. Vậy $a - b = 1 \Rightarrow a = 2k + 1; b = 2k$.

*Đáp số:* Các bộ ba $(p, a, b)$ cần tìm là $(2; 2k - 1; 2k - 1)$, $(2; 2k + 3; 2k)$, $(2; 2k; 2k + 3)$, $(3; 2k + 1; 2k)$, $(3; 2k; 2k + 1)$ với $k \in \mathbb{N}^*$.

*Nhận xét:* Ngoài bạn Khiêm, nhiều bạn từ Sóc Trăng, Quảng Bình, Nghệ An, Thanh Hóa, Hà Nội, Cần Thơ, Đồng Tháp có lời giải tốt. — **Đặng Hùng Thắng**

## Bài T11/507

*Tìm tất cả các hàm $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn:*

$$f((x + z)(y + z)) = (f(x) + f(z))(f(y) + f(z)) \quad (1), \quad \forall x, y, z \in \mathbb{R}.$$

**Lời giải** *(Theo đa số các bạn)*.
- Xét $f(t) = c$ là hàm hằng: thay $(0, 0, 0)$ vào (1) thu được $f(0) = 4[f(0)]^2 \Leftrightarrow f(0) = 0$ hoặc $f(0) = \dfrac{1}{4}$. Cả hai hàm $f(x) = 0$ và $f(x) = \dfrac{1}{4}$ đều thỏa mãn.
- Xét $f(t) \not\equiv c$: thay $(x, z) = (0, 0)$ vào (1) thu được $f(0) = 2f(0)(f(y) + f(0)) \Rightarrow f(0) = 0$.
  Thay $z = -x$ vào (1): $0 = (f(x) + f(-x))(f(y) + f(-x)), \forall x, y \in \mathbb{R}$ (2). Vì $f$ không hằng nên $f(x) + f(-x) = 0, \forall x \in \mathbb{R}$, suy ra $f$ là hàm lẻ.
  Thay $(x, y, z) = (t, t, t)$ vào (1): $f(4t^2) = 4(f(t))^2, \forall t \in \mathbb{R}$ (3), suy ra $f(t) \ge 0$ khi $t > 0$.
  Thay $(y, z)$ bởi $(x, y)$ vào (1): $f((x + y)^2) = (f(x) + f(y))^2, \forall x, y \in \mathbb{R}$ (4).
  Kết hợp (3) và (4) thu được $4f^2\left(\dfrac{x + y}{2}\right) = f\left[4\left(\dfrac{x + y}{2}\right)^2\right] = f[(x + y)^2] = [f(x) + f(y)]^2 \Rightarrow f\left(\dfrac{x + y}{2}\right) = \dfrac{f(x) + f(y)}{2}, \forall x, y \in \mathbb{R}$.
  Kết hợp $f(0) = 0$, suy ra $f(x + y) = f(x) + f(y), \forall x, y \in \mathbb{R}$ (5). Do $f(t) \ge 0$ với $t > 0$ nên $f$ đơn điệu tăng trên $\mathbb{R}^+$, suy ra $f(t) = at$ ($a > 0$). Thế vào (1) thu được $a = 1$ và $f(t) = t$.

*Kết luận:* $f(t) = 0$, $f(t) = \dfrac{1}{4}$, $f(t) = t, \forall t \in \mathbb{R}$.

*Nhận xét:* Nhiều bạn học sinh gửi lời giải đúng. — **Nguyễn Văn Mậu**

## Bài T12/507

*Cho $\triangle ABC$ và điểm $M$ thuộc cạnh $BC$. Các đường đối trung qua $M$ của các tam giác $MAB, MAC$ cắt các đường tròn $(MAB), (MAC)$ lần lượt tại $Q, R$ khác $M$. $P$ thuộc đường thẳng $BC$ sao cho $AP \perp AM$. Gọi tiếp tuyến chung ngoài gần $A$ hơn của các đường tròn $(MAB), (MAC)$ là $l$. Giả sử $l$ song song với $BC$, chứng minh rằng $l$ tiếp xúc với đường tròn $(PQR)$.*

**Lời giải.**

*Bổ đề 1 (Định lí Feuerbach).* Đường tròn nội tiếp và đường tròn Euler của một tam giác tiếp xúc với nhau.

*Bổ đề 2.* Cho $\triangle ABC$, trực tâm $H$. $M$ là trung điểm của $BC$. $K$ là hình chiếu của $H$ trên $AM$. $P$ là giao điểm của $HK$ và đường thẳng qua $A$ song song với $BC$. $E, F$ theo thứ tự là giao điểm thứ hai của $AP$ và các đường tròn $(ABK), (ACK)$. $Q, R$ theo thứ tự là giao điểm thứ hai của đường đối trung đi qua $A$ của các $\triangle AKE, \triangle AKF$ và các đường tròn $(AKE), (AKF)$. Khi đó đường tròn $(PQR)$ tiếp xúc với $BC$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-25-t12-507-h1.svg' | relative_url }}" alt="Hình 1 chứng minh Bổ đề 2 Bài T12/507">
<figcaption>Hình 1.</figcaption>
</figure>

*Chứng minh bổ đề 2.* Gọi $N$ là điểm đối xứng của $A$ qua $M$ (H.1). Dễ thấy $ABNC$ là hình bình hành. Do $H$ là trực tâm $\triangle ABC$ nên $\widehat{HBN} = \widehat{HCN} = 90^\circ$. Kết hợp $\widehat{HKN} = 90^\circ$ suy ra tứ giác $KBNC$ nội tiếp đường tròn đường kính $HN$. Do đó $\overline{MK} \cdot \overline{MA} = -\overline{MK} \cdot \overline{MN} = -\overline{MB} \cdot \overline{MC} = MB^2 = MC^2$, suy ra $BC$ tiếp xúc với $(ABK)$ và $(ACK)$ (1).

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-26-t12-507-h2.svg' | relative_url }}" alt="Hình 2 phép nghịch đảo tâm A trong Bổ đề 2 Bài T12/507">
<figcaption>Hình 2.</figcaption>
</figure>

Qua phép nghịch đảo tâm $A$ phương tích bất kì, $B, C, K, P, Q, R$ biến thành $B^*, C^*, K^*, P^*, Q^*, R^*$; đường thẳng $BC$ biến thành $(AB^*C^*)$; các đường tròn $(ABK), (ACK)$ biến thành đường thẳng $K^*E^*, K^*F^*$; $P^*$ là trung điểm đường kính $AK^*$ nên $(P^*Q^*R^*)$ là đường tròn Euler của $\triangle K^*E^*F^*$, còn $(AB^*C^*)$ là đường tròn nội tiếp (hoặc bàng tiếp) của $\triangle K^*E^*F^*$ (H.2). Theo Bổ đề 1, $(AB^*C^*)$ và $(P^*Q^*R^*)$ tiếp xúc nhau, nghĩa là $(PQR)$ tiếp xúc với $BC$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-27-t12-507-h3.svg' | relative_url }}" alt="Hình 3 chứng minh Bài T12/507">
<figcaption>Hình 3.</figcaption>
</figure>

*Trở lại bài toán T12.* Gọi $K, L$ theo thứ tự là tiếp điểm của $l$ với $(MAB), (MAC)$; $H$ là trực tâm $\triangle MKL$; $S$ là giao điểm của $MA$ và $KL$; $N$ là điểm đối xứng của $M$ qua $S$ (H.3). Dễ thấy $MKNL$ là hình bình hành và $\widehat{HKN} = \widehat{HLN} = 90^\circ$, nên $\triangle NKL$ nội tiếp đường tròn đường kính $HN$ (1). Lại có $\overline{SA} \cdot \overline{SN} = -\overline{SA} \cdot \overline{SM} = -MB^2 = \overline{MB} \cdot \overline{MC}$, suy ra tứ giác $AKNL$ nội tiếp (2). Từ (1) và (2) suy ra $A$ là hình chiếu của $H$ trên $MS$. Áp dụng Bổ đề 2 cho $\triangle MKL$, ta được đường tròn $(PQR)$ tiếp xúc với $l$.

*Nhận xét:* Bài toán này khó, không có bạn nào tham gia giải. — **Nguyễn Minh Hà**

## Bài L1/507

*Sóng cơ truyền từ một nguồn điểm trên mặt nước với bước sóng $12\text{ cm}$ và tốc độ $6\text{ m/s}$. Hai điểm $A, B$ cùng nằm trên một phương truyền sóng cách nhau $2\text{ cm}$. Tại thời điểm $t$, khi li độ dao động tại $A$ là $u_A = +2\text{ cm}$ thì li độ dao động tại $B$ là $u_B = -2\text{ cm}$. Biết sóng truyền từ $B$ đến $A$. Điểm $A$ có li độ $2\sqrt{3}\text{ cm}$ sau thời gian ngắn nhất kể từ thời điểm $t$ là bao nhiêu?*

**Lời giải.** Do sơ suất đề bài thiếu dữ kiện: biên độ dao động của các phần tử là $a = 4\text{ cm}$. Gọi $C$ là trung điểm của $AB$. Ta có $AC = 1\text{ cm} = \dfrac{\lambda}{12}$, $T = \dfrac{\lambda}{v} = 0{,}02\text{ s}$. Khi điểm $A$ có li độ $u_A = \dfrac{a}{2}$ nó đang đi ngược chiều dương vì sau đó $A$ có trạng thái dao động giống như $C$ và ở vị trí cân bằng. Thời gian đi từ vị trí cân bằng tới điểm có li độ $2\sqrt{3} = \dfrac{a\sqrt{3}}{2}$ là $\dfrac{T}{6}$. Thời gian cần tìm là:

$$\frac{T}{12} + \frac{T}{2} + \frac{T}{6} = \frac{3T}{4} = 0{,}015\text{ (s)}.$$

— **Nguyễn Xuân Quang**

## Bài L2/507

*Đặt điện áp xoay chiều $u = U_0 \cos \omega t$ (với $U_0$ và $\omega$ không đổi) vào hai đầu đoạn mạch $AB$ nối tiếp gồm: biến trở $R$, cuộn dây có độ tự cảm $L$ và điện trở $r$, tụ điện có điện dung $C$. Biết $LC\omega^2 = 2$. Gọi $\mathscr{P}$ là công suất tiêu thụ của đoạn mạch $AB$. Đồ thị trong hệ tọa độ $RO\mathscr{P}$ biểu diễn sự phụ thuộc $\mathscr{P}$ vào $R$ trong trường hợp lúc đầu ứng với đường (1) và trong trường hợp nối tắt cuộn dây ứng với đường (2) như hình bên. Giá trị của điện trở $r$ là bao nhiêu?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-28-l2-507.svg' | relative_url }}" alt="Đồ thị công suất P theo biến trở R cho Bài L2/507">
<figcaption>Đồ thị Bài L2/507.</figcaption>
</figure>

**Lời giải.** $LC\omega^2 = 2 \Rightarrow L\omega = \dfrac{2}{C\omega} \Rightarrow Z_L = 2Z_C$.

Từ đường (1) trên đồ thị, ta có:

$$\mathscr{P} = \frac{U^2 R}{(R + r)^2 + (Z_L - Z_C)^2} = \frac{U^2 R}{(R + r)^2 + Z_C^2}.$$

Theo Cauchy $\Rightarrow \begin{cases} R = \sqrt{r^2 + Z_C^2} \\ \mathscr{P}_{1\max} = \dfrac{U^2}{2\left(\sqrt{r^2 + Z_C^2} + r\right)} \end{cases}$ (1).

Từ đường (2) trên đồ thị, ta có $\mathscr{P} = \dfrac{U^2 R}{R^2 + Z_C^2}$. Theo Cauchy $\Rightarrow \begin{cases} R = Z_C \\ \mathscr{P}_{2\max} = \dfrac{U^2}{2Z_C} \end{cases}$ (2).

Từ đồ thị: $\mathscr{P}_{1\max} = \dfrac{3}{5}\mathscr{P}_{2\max}$ (và khi $R = 30\,\Omega \Rightarrow \mathscr{P}_{2\max}$ tại $Z_C = 30\,\Omega$, với đường (1) và (2) giao nhau/cân bằng):

$$\frac{1}{2 \cdot 30} = \frac{30}{(30 + r)^2 + Z_C^2} \quad \text{và hệ phương trình (3), (4)} \Rightarrow r = 270\text{ (}\Omega\text{)}.$$

*Nhận xét:* Rất tiếc là không bạn nào có lời giải đúng cho đề ra kì này. — **Đinh Thị Thái Quỳnh**
