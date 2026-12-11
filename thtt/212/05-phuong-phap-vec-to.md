---
layout: thtt_article
title: "Phương pháp véctơ"
slug: "05-phuong-phap-vec-to"
section: "Phương pháp giải toán"
author: "Phạm Bảo (Hà Nội)"
issue: 212
month: "2"
year: 1995
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/212/05-phuong-phap-vec-to/
---

Trong toán học, khi mở rộng một khái niệm nào đó thì đồng thời với sự mở rộng đó ta có một phương pháp mới, một công cụ mới để giải các bài toán.

Trong hình học thì *véctơ* là một ví dụ. Khi mở rộng khái niệm «đoạn thẳng» (vô hướng) sang véctơ — đoạn thẳng có hướng — ta có một phương pháp mới: *Phương pháp véctơ*. Nhờ có phương pháp này các bài toán như song song, vuông góc, thẳng hàng, đồng quy v.v... nói chung được giải một cách dễ dàng hơn.

Tư tưởng chủ đạo của phương pháp véctơ là: Hãy xem xét các đoạn thẳng không chỉ với sự khác nhau về độ dài (mô đun) mà cả về sự khác nhau giữa phương (hoặc hướng) của chúng, tức là góc làm thành bởi các đoạn thẳng đó. Một hình nào đó trong không gian hai chiều sẽ được xác định bởi một hệ gồm hai véctơ $\vec{u}, \vec{v} \ne \vec{0}$ không cùng phương, cùng xuất phát từ một điểm $O$ nào đó gọi là gốc. Ta gọi hệ này là hệ cơ sở và kí hiệu là $(O, \vec{u}, \vec{v})$. Trong không gian ba chiều thì hệ cơ sở gồm ba véctơ $\vec{u}, \vec{v}, \vec{w} \ne \vec{0}$ không đồng phẳng cùng xuất phát từ gốc $O$ và kí hiệu là $(O, \vec{u}, \vec{v}, \vec{w})$. Trường hợp đặc biệt của các hệ trên chính là các hệ trực chuẩn thông thường. Để làm rõ các ý tưởng này ta hãy xét các ví dụ.

### Ví dụ 1

Chứng minh rằng trong mọi tam giác $ABC$ ta có:
$$\cos A + \cos B + \cos C \le \frac{3}{2}. \tag{1}$$

*Giải:* Quan sát bất đẳng thức $(1)$ ta thấy nó không phụ thuộc độ dài mà chỉ phụ thuộc góc, tức phương của các cạnh. Do đó trên $AB, BC, CA$ lần lượt lấy các véctơ đơn vị $\vec{e}_1, \vec{e}_2, \vec{e}_3$ *(hình 1)*. Góc làm thành bởi $(\vec{e}_1, \vec{e}_2) = \pi - B$, $(\vec{e}_2, \vec{e}_3) = \pi - C$, $(\vec{e}_3, \vec{e}_1) = \pi - A$ và $|\vec{e}_1| = |\vec{e}_2| = |\vec{e}_3| = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-16-vecto-h1.svg' | relative_url }}" alt="Hình 1 — Các véctơ đơn vị trên ba cạnh tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Từ bất đẳng thức $(\vec{e}_1 + \vec{e}_2 + \vec{e}_3)^2 \ge 0$, khai triển ra ta có:
$$1^2 + 1^2 + 1^2 + 2(\vec{e}_1 \cdot \vec{e}_2 + \vec{e}_2 \cdot \vec{e}_3 + \vec{e}_3 \cdot \vec{e}_1) \ge 0.$$

Thay $\vec{e}_1 \cdot \vec{e}_2 = \cos(\pi - B) = -\cos B$, $\vec{e}_2 \cdot \vec{e}_3 = -\cos C$, $\vec{e}_3 \cdot \vec{e}_1 = -\cos A$, ta có:
$$\cos A + \cos B + \cos C \le \frac{3}{2}.$$

Dấu «$=$» xảy ra khi $\vec{e}_1 + \vec{e}_2 + \vec{e}_3 = \vec{0}$, khi đó tam giác $ABC$ đồng dạng với tam giác có các cạnh là các véctơ đơn vị nên nó là tam giác đều.

### Ví dụ 2

Cho tam giác $ABC$, từ một điểm $P$ trên cạnh $BC$ kẻ $PN \parallel AB$ cắt $AC$ tại $N$; $PM \parallel AC$ cắt $AB$ tại $M$. Xác định vị trí của $P$ sao cho $MN$ có độ dài ngắn nhất.

*Giải:* Lấy $(A, \overrightarrow{AB}, \overrightarrow{AC})$ làm hệ véctơ cơ sở. Đặt $\dfrac{BP}{BC} = x$, suy ra $\dfrac{PC}{BC} = 1 - x$ với $0 < x < 1$. Từ $\dfrac{BP}{BC} = \dfrac{AN}{AC} = x$ và $\dfrac{PC}{BC} = \dfrac{MA}{BA} = 1 - x$, ta có $\overrightarrow{AN} = x\overrightarrow{AC}$ và $\overrightarrow{AM} = (1 - x)\overrightarrow{AB}$.

Do đó:
$$\overrightarrow{MN} = \overrightarrow{AN} - \overrightarrow{AM} = x\overrightarrow{AC} - (1 - x)\overrightarrow{AB} = x(\overrightarrow{AC} + \overrightarrow{AB}) + \overrightarrow{BA}.$$

Thay $\overrightarrow{AC} + \overrightarrow{AB} = \overrightarrow{AD}$ (đường chéo của hình bình hành $ABDC$) và $x\overrightarrow{AD} = \overrightarrow{AQ}$ thì $\overrightarrow{MN} = \overrightarrow{BA} + \overrightarrow{AQ} = \overrightarrow{BQ}$, tứ giác $MBQN$ là hình bình hành *(hình 2)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-17-vecto-h2.svg' | relative_url }}" alt="Hình 2 — Tìm vị trí điểm P để MN ngắn nhất">
  <figcaption>Hình 2</figcaption>
</figure>

Để $MN$ ngắn nhất thì $BQ$ phải ngắn nhất, tức $BQ \perp AD$. Từ đó suy ra cách dựng điểm $P$. Dễ thấy được nếu tam giác $ABC$ vuông tại $A$ thì $AP \perp BC$.

### Ví dụ 3

Đáy của hình hộp đứng $ABCDA_1B_1C_1D_1$ là hình vuông $ABCD$. Xác định góc lớn nhất làm bởi đường thẳng $BD_1$ và mặt phẳng $BDC_1$.

*Giải:* Hệ cơ sở $(C, \overrightarrow{CB}, \overrightarrow{CD}, \overrightarrow{CC_1})$ là hệ trực chuẩn. Đặt $|\overrightarrow{CB}| = |\overrightarrow{CD}| = a$, $|\overrightarrow{CC_1}| = b$. Dễ thấy $\overrightarrow{BD_1} = (-a, a, b)$.

Mặt phẳng $BC_1D$ là mặt phẳng chắn trên ba trục tọa độ nên có phương trình là:
$$\frac{x}{a} + \frac{y}{a} + \frac{z}{b} = 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-18-vecto-h3.svg' | relative_url }}" alt="Hình 3 — Hình hộp đứng ABCDA1B1C1D1 và góc giữa BD1 với mặt phẳng BC1D">
  <figcaption>Hình 3</figcaption>
</figure>

Véctơ pháp tuyến của mặt phẳng là $\vec{n} = \left(\dfrac{1}{a}, \dfrac{1}{a}, \dfrac{1}{b}\right)$. Gọi $\alpha$ là góc làm bởi $BD_1$ và mặt phẳng $BC_1D$ thì:
$$\sin\alpha = |\cos(\overrightarrow{BD_1}, \vec{n})| = \frac{1}{\sqrt{2a^2 + b^2}\sqrt{\dfrac{2}{a^2} + \dfrac{1}{b^2}}} = \frac{1}{\sqrt{2\left(\dfrac{a^2}{b^2} + \dfrac{b^2}{a^2}\right) + 5}}.$$

Mà $\dfrac{a^2}{b^2} + \dfrac{b^2}{a^2} \ge 2$ nên $\sin\alpha$ lớn nhất khi $\dfrac{a^2}{b^2} + \dfrac{b^2}{a^2} = 2$, tức $a = b$ và $\sin\alpha = \dfrac{1}{3}$. Khi đó hình hộp là hình lập phương và góc $\alpha$ xác định như ở hình 3.

---

Qua các ví dụ trên ta đã thấy cách vận dụng «phương và độ dài» trong phương pháp véctơ. Tuy nhiên để thấy được phương hướng vận dụng và lời giải được ngắn gọn cần chú ý đến những bài toán cơ bản sau đây (vì khuôn khổ bài báo có hạn kì này chỉ xin nêu bài toán thứ nhất).

### Bài toán I: «Phân tích một véctơ theo các véctơ cơ sở»

1. Trong không gian hai chiều cho hệ cơ sở $(O, \overrightarrow{OA}, \overrightarrow{OB})$. Chứng minh rằng với mọi điểm $C$ thuộc đường thẳng $AB$ ta có:
   $$\overrightarrow{OC} = \alpha\overrightarrow{OA} + \beta\overrightarrow{OB} \quad \text{với } \alpha + \beta = 1 \text{ và } \alpha, \beta \in \mathbb{R}. \tag{I}$$
2. Trong không gian ba chiều cho hệ $(O, \overrightarrow{OA}, \overrightarrow{OB}, \overrightarrow{OC})$. Chứng minh rằng với mọi điểm $D$ thuộc mặt phẳng $ABC$ ta có:
   $$\overrightarrow{OD} = \alpha\overrightarrow{OA} + \beta\overrightarrow{OB} + \gamma\overrightarrow{OC} \quad \text{với } \alpha + \beta + \gamma = 1 \text{ và } \alpha, \beta, \gamma \in \mathbb{R}. \tag{II}$$

*Chứng minh:*
1. Đặt $\dfrac{\overline{AC}}{\overline{AB}} = x$ ($x \in \mathbb{R}$), ta có $\overrightarrow{AC} = x\overrightarrow{AB}$ nên:
   $$\overrightarrow{OC} = \overrightarrow{OA} + \overrightarrow{AC} = \overrightarrow{OA} + x\overrightarrow{AB} = \overrightarrow{OA} + x(\overrightarrow{OB} - \overrightarrow{OA}) = (1 - x)\overrightarrow{OA} + x\overrightarrow{OB}.$$
   Cho $1 - x = \alpha$, $x = \beta$ ta có điều cần chứng minh *(hình 4a)*. Cần chú ý rằng với mỗi điểm $C$ nhất định trên $AB$ thì có một số $x$ duy nhất, do đó cặp $(\alpha, \beta)$ là duy nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-19-vecto-h4a.svg' | relative_url }}" alt="Hình 4a — Phân tích véctơ OC theo OA và OB">
  <figcaption>Hình 4a</figcaption>
</figure>

2. Tương tự như trường hợp 1: biểu diễn $\overrightarrow{OE}$ theo $\overrightarrow{OB}, \overrightarrow{OC}$ và $\overrightarrow{OD}$ theo $\overrightarrow{OA}, \overrightarrow{OE}$ *(hình 4b)* ta có điều cần chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-20-vecto-h4b.svg' | relative_url }}" alt="Hình 4b — Phân tích véctơ OD theo OA, OB và OC">
  <figcaption>Hình 4b</figcaption>
</figure>

**Chú ý:** Một hệ quả rất thường gặp của $(\text{I})$ là: Trong không gian cho 2 đoạn thẳng $AB$ và $CD$, nếu 2 điểm $M$ trên $AB$, $N$ trên $CD$ cùng chia $AB$ và $CD$ theo tỉ số $\dfrac{AM}{AB} = \dfrac{CN}{CD} = x$ thì:
$$\overrightarrow{MN} = (1 - x)\overrightarrow{AC} + x\overrightarrow{BD}. \tag{$\text{I}'$}$$

Để chứng minh $(\text{I}')$ chỉ cần lấy một điểm $O$ tùy ý làm gốc, phân tích $\overrightarrow{MN} = \overrightarrow{ON} - \overrightarrow{OM}$ rồi vận dụng như trường hợp 1.

Sau đây là một số ví dụ áp dụng.

### Ví dụ 4

Trong mặt phẳng cho 3 véctơ $\overrightarrow{OA}, \overrightarrow{OB}, \overrightarrow{OC}$ có $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = \vec{0}$. Một đường thẳng $d$ cắt $OA, OB$ và $OC$ kéo dài tại $A', B', C'$. Chứng minh hệ thức:
$$\frac{\overline{OA}}{\overline{OA'}} + \frac{\overline{OB}}{\overline{OB'}} + \frac{\overline{OC}}{\overline{OC'}} = 0.$$

*Giải:* Đặt $\dfrac{\overline{OA'}}{\overline{OA}} = m$, $\dfrac{\overline{OB'}}{\overline{OB}} = n$, $\dfrac{\overline{OC'}}{\overline{OC}} = p$ ($m, n, p \in \mathbb{R}$). Ta có $\overrightarrow{OA'} = m\overrightarrow{OA}$, $\overrightarrow{OB'} = n\overrightarrow{OB}$, $\overrightarrow{OC'} = p\overrightarrow{OC}$. Theo $(\text{I})$ ta có $\overrightarrow{OC'} = \alpha\overrightarrow{OA'} + \beta\overrightarrow{OB'}$ với $\alpha + \beta = 1$, hay:
$$p\overrightarrow{OC} = \alpha m\overrightarrow{OA} + \beta n\overrightarrow{OB}.$$

Thay $\overrightarrow{OC} = -\overrightarrow{OA} - \overrightarrow{OB}$, ta được:
$$p(-\overrightarrow{OA} - \overrightarrow{OB}) = \alpha m\overrightarrow{OA} + \beta n\overrightarrow{OB} \iff -p = \alpha m = \beta n \implies \alpha = -\frac{p}{m},\; \beta = -\frac{p}{n}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-21-vecto-h5.svg' | relative_url }}" alt="Hình 5 — Đường thẳng cắt ba tia OA, OB, OC tại A', B', C'">
  <figcaption>Hình 5</figcaption>
</figure>

Vì $\alpha + \beta = 1$ nên:
$$-\frac{p}{m} - \frac{p}{n} = 1 \iff \frac{1}{p} + \frac{1}{m} + \frac{1}{n} = 0, \quad \text{do đó } \frac{\overline{OA}}{\overline{OA'}} + \frac{\overline{OB}}{\overline{OB'}} + \frac{\overline{OC}}{\overline{OC'}} = 0.$$

### Ví dụ 5

Cho hình chóp $SABCD$. Đáy $ABCD$ là hình bình hành. Một mặt phẳng $(P)$ cắt $SA, SB, SC, SD$ theo thứ tự tại $K, L, M, N$. Chứng minh rằng:
$$\frac{SA}{SK} + \frac{SC}{SM} = \frac{SB}{SL} + \frac{SD}{SN}.$$
*(Đề tuyển sinh vào đại học số 57 câu Vb)*

*Giải:* Lấy hệ cơ sở là $(S, \overrightarrow{SA}, \overrightarrow{SB}, \overrightarrow{SD})$. Đặt $\overrightarrow{SA} = \vec{a}$, $\overrightarrow{SB} = \vec{b}$, $\overrightarrow{SD} = \vec{c}$, và $\dfrac{SK}{SA} = x$, $\dfrac{SL}{SB} = y$, $\dfrac{SM}{SC} = z$, $\dfrac{SN}{SD} = t$. Từ đó $\overrightarrow{SK} = x\vec{a}$, $\overrightarrow{SL} = y\vec{b}$, $\overrightarrow{SM} = z\overrightarrow{SC}$, $\overrightarrow{SN} = t\vec{c}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-22-vecto-h6.svg' | relative_url }}" alt="Hình 6 — Hình chóp SABCD và thiết diện KLMN">
  <figcaption>Hình 6</figcaption>
</figure>

Theo $(\text{II})$ ta có $\overrightarrow{SM} = \alpha\overrightarrow{SK} + \beta\overrightarrow{SL} + \gamma\overrightarrow{SN}$ với $\alpha + \beta + \gamma = 1$, hay $z\overrightarrow{SC} = \alpha x\vec{a} + \beta y\vec{b} + \gamma t\vec{c}$. Nhưng $\overrightarrow{SC} = \vec{b} + \vec{c} - \vec{a}$ nên:
$$z(\vec{b} + \vec{c} - \vec{a}) = \alpha x\vec{a} + \beta y\vec{b} + \gamma t\vec{c} \iff \alpha x = -z,\; \beta y = z,\; \gamma t = z \iff \alpha = -\frac{z}{x},\; \beta = \frac{z}{y},\; \gamma = \frac{z}{t}.$$

Mà $\alpha + \beta + \gamma = -\dfrac{z}{x} + \dfrac{z}{y} + \dfrac{z}{t} = 1 \iff \dfrac{1}{z} + \dfrac{1}{x} = \dfrac{1}{y} + \dfrac{1}{t}$. Vậy:
$$\frac{SA}{SK} + \frac{SC}{SM} = \frac{SB}{SL} + \frac{SD}{SN}.$$

### Ví dụ 6

Cho hình lập phương $ABCDA'B'C'D'$ cạnh $a$. $M$ thuộc đoạn $AD'$, $N$ thuộc đoạn $BD$ với $AM = DN = x$ ($0 < x < a\sqrt{2}$):
1. Chứng minh rằng với $x = \dfrac{a\sqrt{2}}{3}$ thì đoạn $MN$ ngắn nhất.
2. Khi $MN$ ngắn nhất hãy chứng minh $MN$ là đường vuông góc chung của $AD'$ và $DB$, đồng thời $MN \parallel A'C$.
3. Chứng minh rằng khi $x$ thay đổi thì $MN \parallel$ mặt phẳng $(A'BCD')$.
*(Đề thi tuyển sinh vào đại học số 42 câu IVb)*

*Giải:* Chọn hệ cơ sở trực chuẩn $(D, \overrightarrow{DA}, \overrightarrow{DC}, \overrightarrow{DD'})$. Đặt $\overrightarrow{DA} = \vec{a}$, $\overrightarrow{DC} = \vec{b}$, $\overrightarrow{DD'} = \vec{c}$. Ta có $|\vec{a}| = |\vec{b}| = |\vec{c}| = a$, $\vec{a}\cdot\vec{b} = \vec{b}\cdot\vec{c} = \vec{c}\cdot\vec{a} = 0$, $\vec{a}^2 = \vec{b}^2 = \vec{c}^2 = a^2$. Đặt $\dfrac{AM}{AD'} = \dfrac{DN}{DB} = \dfrac{x}{a\sqrt{2}} = k$ ($0 < k < 1$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-23-vecto-h7.svg' | relative_url }}" alt="Hình 7 — Hình lập phương ABCDA'B'C'D' và đoạn MN">
  <figcaption>Hình 7</figcaption>
</figure>

1. Ta có $\overrightarrow{AD'} = \overrightarrow{DD'} - \overrightarrow{DA} = \vec{c} - \vec{a}$, $\overrightarrow{DB} = \vec{a} + \vec{b}$, $\overrightarrow{AD} = -\vec{a}$, $\overrightarrow{D'B} = \overrightarrow{DB} - \overrightarrow{DD'} = \vec{a} + \vec{b} - \vec{c}$. Theo $(\text{I}')$ ta có $\overrightarrow{MN} = (1 - k)\overrightarrow{AD} + k\overrightarrow{D'B}$ *(hình 7)*, hay:
   $$\overrightarrow{MN} = (1 - k)(-\vec{a}) + k(\vec{a} + \vec{b} - \vec{c}) = (2k - 1)\vec{a} + k\vec{b} - k\vec{c}.$$
   Do đó:
   $$MN^2 = \left[(2k - 1)^2 + k^2 + k^2\right]a^2 = (6k^2 - 4k + 1)a^2.$$
   $MN$ ngắn nhất khi $6k^2 - 4k + 1$ nhỏ nhất, từ đó $k = \dfrac{1}{3}$ và $\dfrac{x}{a\sqrt{2}} = \dfrac{1}{3} \iff x = \dfrac{a\sqrt{2}}{3}$.

2. Khi $k = \dfrac{1}{3}$, $\overrightarrow{MN} = \dfrac{1}{3}\left[\vec{b} - (\vec{a} + \vec{c})\right]$. Ta tính:
   $$\overrightarrow{MN} \cdot \overrightarrow{AD'} = \frac{1}{3}\left[\vec{b} - (\vec{a} + \vec{c})\right](\vec{c} - \vec{a}) = \frac{1}{3}(a^2 - a^2) = 0,$$
   $$\overrightarrow{MN} \cdot \overrightarrow{DB} = \frac{1}{3}\left[\vec{b} - (\vec{a} + \vec{c})\right](\vec{a} + \vec{b}) = \frac{1}{3}(-a^2 + a^2) = 0.$$
   Vậy $MN$ là đường vuông góc chung của $AD'$ và $BD$. Mặt khác $\overrightarrow{A'C} = \overrightarrow{DC} - \overrightarrow{DA'} = \vec{b} - (\vec{a} + \vec{c}) = 3\overrightarrow{MN}$, do đó $MN \parallel A'C$.

3. Thay $\overrightarrow{AD} = \overrightarrow{BC}$ vào $\overrightarrow{MN} = (1 - k)\overrightarrow{AD} + k\overrightarrow{D'B}$, ta được:
   $$\overrightarrow{MN} = (1 - k)\overrightarrow{BC} + k\overrightarrow{D'B}.$$
   Hệ thức này chứng tỏ $\overrightarrow{MN}$ đồng phẳng với $\overrightarrow{BC}$ và $\overrightarrow{D'B}$, tức $MN \parallel$ mặt phẳng $(A'BCD')$.
