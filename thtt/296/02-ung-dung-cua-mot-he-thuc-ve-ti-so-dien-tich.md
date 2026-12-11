---
layout: thtt_article
title: "Ứng dụng của một hệ thức về tỉ số diện tích"
slug: "02-ung-dung-cua-mot-he-thuc-ve-ti-so-dien-tich"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Đức Trường (GV THCS Đa Tốn – Gia Lâm, Hà Nội)"
issue: 296
month: "02"
year: 2002
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/296/02-ung-dung-cua-mot-he-thuc-ve-ti-so-dien-tich/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong bài viết này, chúng ta sẽ đề cập đến một ứng dụng của một hệ thức hình học xuất phát từ công thức tính diện tích $S(ABC) = \dfrac{1}{2}AB\cdot AC\cdot \sin A$ và được phát biểu như sau:

Nếu một đường thẳng cắt hai cạnh $AB, AC$ của tam giác $ABC$ tại $B', C'$ thì:
$$\frac{S(AB'C')}{S(ABC)} = \frac{AB'\cdot AC'}{AB\cdot AC}. \qquad (1)$$
Việc chứng minh hệ thức (1) khá dễ dàng và xin nhường cho bạn đọc. Dưới đây thông qua một số bài toán, chúng tôi muốn chỉ ra rằng sử dụng hệ thức (1) có thể giải được một số bài toán hình học khá ngắn gọn.

**Bài 1.** *Cho tam giác $ABC$ có $AM$ là trung tuyến. Một đường thẳng $d$ cắt cạnh $AB, AC$ và $AM$ lần lượt tại $E, F$ và $I$. Chứng minh rằng:*
$$\frac{AB}{AE} + \frac{AC}{AF} = 2\frac{AM}{AI}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1 minh họa Bài 1">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** (Hình 1) Do $S(ABC) = 2S(ABM) = 2S(ACM)$ nên sử dụng hệ thức (1) có:
$$\frac{2AE\cdot AF}{AB\cdot AC} = \frac{2S(AEF)}{S(ABC)} = \frac{2S(AEI)}{2S(ABM)} + \frac{2S(AIF)}{2S(ACM)} = \frac{AE\cdot AI}{AB\cdot AM} + \frac{AF\cdot AI}{AC\cdot AM}.$$
Từ đó $\dfrac{AI\cdot AC}{AM\cdot AF} + \dfrac{AI\cdot AB}{AM\cdot AE} = 2$. Suy ra đpcm.

**Bài 2.** *Cho góc $xOy$ nhọn và điểm $M$ nằm trong góc đó. Đường thẳng $d$ đi qua $M$ cắt $Ox, Oy$ lần lượt tại $A, B$. Xác định đường thẳng $d$ để $S(OAB)$ đạt giá trị nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2 minh họa Bài 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Qua $M$ kẻ $ME \parallel Oy$ và cắt $Ox$ tại $E$, kẻ $MF \parallel Ox$ và cắt $Oy$ tại $F$ thì $E, F$ cố định (Hình 2). Theo hệ thức (1) và sử dụng bất đẳng thức $4xy \le (x + y)^2$ có:
$$\frac{S(OEF)}{S(OAB)} = \frac{OE}{OA}\cdot\frac{OF}{OB} \le \frac{1}{4}\left(\frac{OE}{OA} + \frac{OF}{OB}\right)^2 = \frac{1}{4}\left(\frac{BM}{AB} + \frac{AM}{AB}\right)^2 = \frac{1}{4} \implies S(OAB) \ge 4S(OEF),$$
mà $S(OEF)$ không đổi nên $S(OAB)$ nhỏ nhất bằng $4S(OEF)$ khi $\dfrac{OE}{OA} = \dfrac{OF}{OB}$ hay $d \parallel EF$.

**Bài 3.** *Trên ba cạnh $AB, BC, CA$ của tam giác $ABC$ lần lượt lấy $M, N, P$ sao cho $\dfrac{AM}{MB} = \dfrac{BN}{NC} = \dfrac{CP}{PA} = k$. Tìm $k$ để $S(MNP) = \dfrac{5}{8}S(ABC)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/figures/fig-02-h3.svg' | relative_url }}" alt="Hình 3 minh họa Bài 3">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** (Hình 3) Từ giả thiết có:
$$\frac{AM}{AB} = \frac{BN}{BC} = \frac{CP}{CA} = \frac{k}{k + 1} \quad \text{và} \quad \frac{MB}{AB} = \frac{NC}{BC} = \frac{PA}{AC} = \frac{1}{k + 1}.$$
Từ hệ thức (1) có:
$$\frac{S(AMP)}{S(ABC)} = \frac{AM}{AB}\cdot\frac{AP}{AC} = \frac{k}{(k + 1)^2}.$$
Tương tự ta có $\dfrac{S(BMN)}{S(ABC)} = \dfrac{k}{(k + 1)^2}$; $\dfrac{S(CNP)}{S(ABC)} = \dfrac{k}{(k + 1)^2}$. Từ đó:
$$\frac{S(MNP)}{S(ABC)} = \frac{S(ABC) - S(AMP) - S(BMN) - S(CNP)}{S(ABC)} = 1 - \frac{3k}{(k + 1)^2}.$$
Để có $\dfrac{S(MNP)}{S(ABC)} = \dfrac{5}{8}$ thì $1 - \dfrac{3k}{(k + 1)^2} = \dfrac{5}{8} \iff (k + 1)^2 = 8k \iff k^2 - 6k + 1 = 0$.

Bài toán có $2$ nghiệm $k_1 = 3 + 2\sqrt{2}$ và $k_2 = 3 - 2\sqrt{2}$.

**Bài 4.** *Cho hình bình hành $ABCD$. Trên các cạnh $BC, CD$ lần lượt lấy các điểm $M, N$ sao cho $\dfrac{BM}{CM} = \dfrac{CN}{2DN} = k$. Gọi $P, Q$ theo thứ tự là giao điểm của $AM, AN$ với $BD$.*
*a) So sánh diện tích của $PMNQ$ và $APQ$.*
*b) Tính diện tích tam giác $AMN$ theo $k$ và theo diện tích của $ABCD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/figures/fig-02-h4.svg' | relative_url }}" alt="Hình 4 minh họa Bài 4">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** (Hình 4)

a) Áp dụng hệ thức (1) có:
$$\frac{S(AMN)}{S(APQ)} = \frac{AM\cdot AN}{AP\cdot AQ} = \frac{AP + PM}{AP}\cdot\frac{AQ + QN}{AQ} = \left(1 + \frac{PM}{AP}\right)\left(1 + \frac{QN}{AQ}\right). \qquad (2)$$
Theo giả thiết có:
$$\frac{BC}{BM} = \frac{BM + CM}{BM} = 1 + \frac{1}{k} = \frac{k + 1}{k}, \qquad (3)$$
$$\frac{DC}{DN} = \frac{DN + CN}{DN} = 1 + 2k. \qquad (4)$$
Theo định lí Talet và (3), (4) thì:
$$\frac{PM}{AP} = \frac{BM}{AD} = \frac{BM}{BC} = \frac{k}{k + 1} \quad \text{và} \quad \frac{QN}{AQ} = \frac{DN}{AB} = \frac{DN}{DC} = \frac{1}{2k + 1}.$$
Thay vào (2) được:
$$\frac{S(AMN)}{S(APQ)} = \left(1 + \frac{k}{k + 1}\right)\left(1 + \frac{1}{2k + 1}\right) = \frac{2k + 1}{k + 1}\cdot\frac{2(k + 1)}{2k + 1} = 2,$$
suy ra $S(PMNQ) = S(APQ)$.

b) Chú ý rằng $S(ABCD) = 2S(ABC) = 2S(ADC) = 2S(CBD)$. Áp dụng hệ thức (1) và (3), (4) có:
$$\frac{S(ABM)}{S(ABC)} = \frac{BM}{BC} = \frac{k}{k + 1}, \qquad \frac{S(ADN)}{S(ADC)} = \frac{DN}{DC} = \frac{1}{2k + 1}.$$
Ta có $\dfrac{CB}{CM} = 1 + k$, $\dfrac{DC}{CN} = \dfrac{2k + 1}{2k}$. Từ đó và từ hệ thức (1) có:
$$\begin{aligned}
\frac{S(AMN)}{S(ABCD)} &= \frac{S(ABCD) - S(ABM) - S(ADN) - S(CMN)}{S(ABCD)} \\
&= 1 - \frac{S(ABM)}{2S(ABC)} - \frac{S(ADN)}{2S(ADC)} - \frac{S(CMN)}{2S(CBD)} \\
&= 1 - \frac{1}{2}\left(\frac{k}{k + 1} + \frac{1}{2k + 1} + \frac{2k}{(k + 1)(2k + 1)}\right) = \frac{2k^2 + 2k + 1}{2(k + 1)(2k + 1)}.
\end{aligned}$$

### Bài tập tự luyện

Sử dụng hệ thức (1) sẽ thuận lợi khi giải một số bài tập sau:

**Bài tập 1.** Cho hình bình hành $ABCD$. Gọi $E, F, G, K$ lần lượt là trung điểm các cạnh $AB, BC, CD, DA$. Tính diện tích đa giác là phần chung của các tứ giác $AGCF, BGDK, CEAK, DEBF$ theo diện tích của hình bình hành.

**Bài tập 2.** Trên các cạnh $AB, BC$ của tam giác $ABC$ lần lượt lấy các điểm $E, F$ (khác các đỉnh). Gọi $D$ là giao điểm của $AF$ và $CE$. Chứng minh rằng $\dfrac{S(BEF)}{S(ABC)} = \dfrac{S(DEF)}{S(DAC)}$.

**Bài tập 3.** Trên cạnh $AB, BC, CD, DA$ của tứ giác $ABCD$ lần lượt lấy các điểm $P, Q, R, S$ sao cho $\dfrac{AP}{PB} = \dfrac{BQ}{QC} = \dfrac{CR}{RD} = \dfrac{DS}{SA} = k$. Xác định $k$ sao cho $S(PQRS) = \dfrac{5}{9}S(ABCD)$.

**Bài tập 4.** Cho góc $xOy$ và điểm $M$ nằm trong đó, một đường thẳng $d$ qua $M$ cắt $Ox, Oy$ theo thứ tự tại $A, B$. Chứng minh rằng $\dfrac{S(OMA)\cdot S(OMB)}{S(OAB)}$ có giá trị không phụ thuộc vào cách chọn đường thẳng $d$.
