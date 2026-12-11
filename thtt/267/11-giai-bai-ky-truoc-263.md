---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 263 và T5–T6/THCS, T5–T6/THPT)"
slug: "11-giai-bai-ky-truoc-263"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 267
month: "09"
year: 1999
magazine_pages: "14–24"
pages: "14–24"
lang: vi
permalink: /thtt/267/11-giai-bai-ky-truoc-263/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/263

**Đề bài.** Tìm giá trị của $m$ để hệ phương trình sau có đúng $2$ nghiệm:
$$\begin{cases} (x + y)^8 = 256 & (1) \\ x^8 + y^8 = m + 2 & (2) \end{cases}$$

**Lời giải** *(của Lê Tâm, 8E, THCS Kỳ Anh, Hà Tĩnh)*.

Giả sử $(x_0, y_0)$ là một nghiệm của hệ phương trình $(1), (2)$. Ta thấy ngay $(y_0, x_0)$; $(-x_0, -y_0)$; $(-y_0, -x_0)$ cũng là các nghiệm của hệ. Vì vậy điều kiện cần để hệ có đúng $2$ nghiệm là phải có $x_0 \ne 0$, $x_0 = y_0$. Thay nghiệm này vào hệ trên ta được $x_0 = \pm 1$ và $2 = m + 2$. Từ đó suy ra $m = 0$.

Ngược lại từ điều kiện $m = 0$ ta được hệ phương trình:
$$\begin{cases} (x + y)^8 = 256 & (3) \\ x^8 + y^8 = 2 & (4) \end{cases}$$
Bằng cách áp dụng liên tiếp bất đẳng thức $(x + y)^2 \le 2(x^2 + y^2)$, ta được:
$$(x + y)^8 \le 2^7(x^8 + y^8) = 256.$$
Từ đó và $(3)$ suy ra $x = y$. Thay giá trị này vào phương trình $(4)$ giải ra ta được hai nghiệm của hệ là $(1, 1)$; $(-1; -1)$.

Vậy giá trị của $m$ để hệ phương trình $(1), (2)$ có đúng $2$ nghiệm là $m = 0$.

*Nhận xét (Tố Nguyên):* Rất nhiều bạn ở Thái Nguyên, Bắc Giang, Bắc Ninh, Phú Thọ, Vĩnh Phúc, Hải Phòng, Hải Dương, Nam Định, Thanh Hóa, Bà Rịa – Vũng Tàu giải đúng bài này với lời giải tốt.

## Bài T2/263

**Đề bài.** Tìm giá trị nhỏ nhất của biểu thức
$$\frac{x^6}{x^3 + y^3} + \frac{y^6}{y^3 + z^3} + \frac{z^6}{z^3 + x^3}$$
trong đó $x, y, z$ là các số dương thỏa mãn điều kiện $xy\sqrt{xy} + yz\sqrt{yz} + zx\sqrt{zx} = 1$.

**Lời giải.** Đặt $a = x^3$; $b = y^3$; $c = z^3$ thì biểu thức đã cho trở thành:
$$Q = \frac{a^2}{a + b} + \frac{b^2}{b + c} + \frac{c^2}{c + a}$$
với $\sqrt{ab} + \sqrt{bc} + \sqrt{ca} = 1$ và $a, b, c > 0$.

Áp dụng bất đẳng thức Bunhiacôpski ta có:
$$\left[\frac{a^2}{a + b} + \frac{b^2}{b + c} + \frac{c^2}{c + a}\right]\big[(a + b) + (b + c) + (c + a)\big] \ge (a + b + c)^2 \implies Q \ge \frac{1}{2}(a + b + c) \qquad (1)$$
Mặt khác, vì $(\sqrt{a} - \sqrt{b})^2 + (\sqrt{b} - \sqrt{c})^2 + (\sqrt{c} - \sqrt{a})^2 \ge 0$ nên:
$$a + b + c \ge \sqrt{ab} + \sqrt{bc} + \sqrt{ca} = 1 \qquad (2)$$
Từ $(1)$ và $(2)$ suy ra $Q \ge \dfrac{1}{2}$.

Ta thấy $Q = \dfrac{1}{2} \iff (1)$ và $(2)$ đồng thời trở thành đẳng thức $\iff a = b = c = \dfrac{1}{3} \iff x = y = z = \dfrac{1}{\sqrt[3]{3}} = \dfrac{\sqrt[3]{9}}{3}$. Do đó giá trị nhỏ nhất của $Q$ là $\dfrac{1}{2}$.

**Nhận xét** *(Lê Thống Nhất)*:

1) Để đi đến bất đẳng thức $(1)$ còn có nhiều cách khác. Chẳng hạn:
$$\frac{a^2}{a + b} + \frac{a + b}{4} \ge 2\sqrt{\frac{a^2}{a + b}\cdot\frac{a + b}{4}} = a.$$
Tương tự: $\dfrac{b^2}{b + c} + \dfrac{b + c}{4} \ge b$; $\dfrac{c^2}{c + a} + \dfrac{c + a}{4} \ge c$. Từ đó suy ra $(1)$.

2) Bài toán có nhiều hướng tổng quát hóa, chẳng hạn: *"Nếu $x_1, x_2, \dots, x_n > 0$ thỏa mãn $\sqrt{x_1 x_2} + \sqrt{x_2 x_3} + \dots + \sqrt{x_{n-1} x_n} + \sqrt{x_n x_1} = a$ thì $\dfrac{x_1^2}{x_1 + x_2} + \dfrac{x_2^2}{x_2 + x_3} + \dots + \dfrac{x_n^2}{x_n + x_1} \ge \dfrac{a}{2}$."*

3) Nhiều bạn đọc trên cả nước (Hà Nội, Hà Tây, Đồng Nai, Nghệ An, Bà Rịa – Vũng Tàu, Quảng Trị, Thái Nguyên, Thanh Hóa, Khánh Hòa, Hà Tĩnh, Quảng Ngãi, Hải Dương, Phú Thọ, Yên Bái, Quảng Nam, Vĩnh Phúc, Nam Định, Thái Bình, ...) đã có nhiều lời giải và suy tư mở rộng cho bài toán này.

## Bài T3/263

**Đề bài.** Cho hình vuông $ABCD$ với tâm $E$. Gọi $M$ là trung điểm của $AB$. Trên các cạnh $BC, CD$ lần lượt lấy hai điểm $G, H$ sao cho hai đường thẳng $MG$ và $AH$ song song với nhau. Hãy tính số đo góc $GEH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/giai-t3-263.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T3/263">
  <figcaption>Hình vẽ Bài T3/263</figcaption>
</figure>

**Lời giải.**

**Cách 1.** Ta có $\triangle ADH \sim \triangle GBM$ vì các góc có cạnh tương ứng song song, từ đó:
$$\frac{DH}{AD} = \frac{MB}{GB} \implies DH \cdot GB = AD \cdot MB.$$
Vì $DE = BE = MB\sqrt{2} = AD \cdot \dfrac{\sqrt{2}}{2}$ nên $DH \cdot GB = DE \cdot BE \implies \dfrac{DH}{DE} = \dfrac{BE}{GB}$.

Từ đó và $\angle HDE = \angle GBE = 45^\circ$ suy ra $\triangle EDH \sim \triangle GBE \implies \angle DEH = \angle BGE$.

Ta có:
$$\angle GEH = 180^\circ - (\angle BEG + \angle DEH) = 180^\circ - (\angle BEG + \angle BGE) = \angle GBE = 45^\circ.$$

**Cách 2** *(của bạn Phạm Tuấn, 8A, THCS Thạch Thất, Hà Tây)*.

Gọi giao điểm của đường thẳng $CD$ với các đường thẳng $ME, MG$ lần lượt là $N, K$. Dựng $KF \parallel ME$ và cắt đường thẳng $EG$ tại $F$. Theo ĐL Talet:
$$\frac{MB}{KC} = \frac{MG}{KG} = \frac{ME}{KF} \implies KC = KF \qquad (1)$$
Từ $HK = AM - NC$ có $NH = KC$ $(2)$. Từ $(1), (2)$ có $NH = KF$ $(3)$.

Từ $(3)$ và $HK = EN$, $KF \parallel EN$ suy ra $\triangle ENH = \triangle HKF \implies HE = HF$ và $\angle EHN = \angle HFK$.

Do đó $\angle EHF = 180^\circ - (\angle EHN + \angle FHK) = 180^\circ - (\angle HFK + \angle FHK) = 90^\circ$. Tam giác $EHF$ vuông cân nên $\angle GEH = 45^\circ$.

**Nhận xét** *(Việt Hải)*:

1) Có $173$ bạn gửi lời giải đều đúng, trong đó $1/3$ là học sinh lớp $8$.

2) Một số bạn chứng minh thêm rằng: *"$GH$ tiếp xúc với đường tròn nội tiếp hình vuông $ABCD$."* Các bạn Lưu Quang Giáp, Nguyễn Văn Dũng (Nghệ An) nhận xét kết luận không đổi nếu thay "trên các cạnh $BC, CD$" bằng "trên các tia $BC, DC$", còn với "trên tia đối của tia $BC$, tia đối của tia $DC$" thì $\angle GEH = 135^\circ$. Bạn Kim Đình Thái (Vĩnh Phúc) chứng minh kết luận vẫn đúng khi thay "hình vuông $ABCD$ tâm $E$ và $M$ là trung điểm $AB$" bởi "hình thoi $ABCD$ tâm $E$ và $M$ là chân đường vuông góc hạ từ $E$ lên $AB$".

## Bài T4/263

**Đề bài.** Cho tam giác $ABC$ với các đường trung tuyến $AM, BN, CP$. Chứng minh rằng:
$$AM + BN + CP \le 4R + r$$
trong đó $R$ và $r$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp của tam giác.

**Lời giải** *(của bạn Phạm Gia Vĩnh Anh, 9T, PTTHNK Trần Phú, Hải Phòng)*.

**Bổ đề.** Cho tam giác $ABC$ nhọn, $O$ là tâm đường tròn ngoại tiếp. $M, N, P$ lần lượt là trung điểm của các cạnh $BC, CA, AB$. Khi đó:
$$OM + ON + OP = R + r.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/giai-t4-263-h1.svg' | relative_url }}" alt="Hình 1 Bài T4/263 — Trường hợp tam giác ABC nhọn">
  <figcaption>Hình 1 (Bài T4/263)</figcaption>
</figure>

*Chứng minh:* Đặt $BC = a = 2NP$; $CA = b = 2PM$; $AB = c = 2MN$ (hình 1). Áp dụng định lí Ptôlêmê cho các tứ giác nội tiếp $APON, BMOP, CNOM$ ta có:
$$\begin{cases} ON \cdot \dfrac{c}{2} + OP \cdot \dfrac{b}{2} = R \cdot \dfrac{a}{2} \\[6pt] OP \cdot \dfrac{a}{2} + OM \cdot \dfrac{c}{2} = R \cdot \dfrac{b}{2} \\[6pt] OM \cdot \dfrac{b}{2} + ON \cdot \dfrac{a}{2} = R \cdot \dfrac{c}{2}. \end{cases}$$
Mặt khác ta có:
$$OM \cdot \frac{a}{2} + ON \cdot \frac{b}{2} + OP \cdot \frac{c}{2} = r\left(\frac{a + b + c}{2}\right).$$
Từ bốn đẳng thức trên suy ra: $OM + ON + OP = R + r$.

Trở lại bài toán.

**Trường hợp 1: $\triangle ABC$ nhọn (hình 1).**

Vẫn kí hiệu như trên, ta có $AM \le AO + OM \implies AM \le R + OM$. Tương tự $BN \le R + ON$; $CP \le R + OP$. Suy ra:
$$AM + BN + CP \le 3R + (OM + ON + OP).$$
Áp dụng bổ đề ta có $AM + BN + CP \le 4R + r$. Đẳng thức xảy ra $\iff O$ đồng thời thuộc $AM, BN, CP \iff O$ là trọng tâm tam giác $ABC \iff$ tam giác $ABC$ đều.

**Trường hợp 2: $\triangle ABC$ không nhọn (hình 2).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/giai-t4-263-h2.svg' | relative_url }}" alt="Hình 2 Bài T4/263 — Trường hợp tam giác ABC không nhọn">
  <figcaption>Hình 2 (Bài T4/263)</figcaption>
</figure>

Giả sử $\angle A \ge 90^\circ$. Vẫn kí hiệu như trên, ta có:
$$\begin{cases} AM \le \dfrac{1}{2}BC = \dfrac{1}{2}a \\[6pt] BN < NP + PB = \dfrac{1}{2}a + \dfrac{1}{2}c \\[6pt] CP < PN + NC = \dfrac{1}{2}a + \dfrac{1}{2}b \end{cases} \implies AM + BN + CP < 2a + \frac{1}{2}(b + c - a).$$
Dễ thấy $2a \le 4R$ $(1)$. Gọi $(I)$ là đường tròn nội tiếp tam giác $ABC$ và $(I)$ tiếp xúc với $AB$ tại $T$. Vì $\angle A \ge 90^\circ$ nên $\angle TAI \ge 45^\circ \implies \angle TIA \le 45^\circ$. Vậy:
$$TA \le TI \implies \frac{1}{2}(b + c - a) \le r \qquad (2)$$
Vì đẳng thức không thể đồng thời xảy ra ở $(1), (2)$ nên ta có $AM + BN + CP < 4R + r$.

Tóm lại: $AM + BN + CP \le 4R + r$.

*Nhận xét (Nguyễn Minh Hà):* Có $104$ bạn tham gia giải nhưng chỉ $8$ bạn giải đúng; đa số quên xét trường hợp tam giác tù hoặc xử lí không chính xác.

## Bài T5/263

**Đề bài.** Cho dãy số $(x_n)$ ($n = 0, 1, 2, \dots$) được xác định bởi:
$$x_0 = 1, \qquad x_{n+1} = \frac{2}{x_n} + \frac{\sqrt{3}}{x_n^2} \quad \text{với mọi } n = 0, 1, 2, \dots$$
Hỏi khi $n \to \infty$ thì dãy số đó có giới hạn hữu hạn không?

**Lời giải.** Giả sử tồn tại giới hạn hữu hạn $\lim\limits_{n \to \infty} x_n = \alpha$. Khi đó $\alpha$ là nghiệm của phương trình:
$$x = \frac{2}{x} + \frac{\sqrt{3}}{x^2} \iff (x - \sqrt{3})(x^2 + \sqrt{3}x + 1) = 0.$$
Do đó $\alpha = \sqrt{3}$. Ta sẽ chứng minh $x_{2n} > x_{2n+2}$ đối với mọi $n \ge 0$. Với $n = 0$ thì
$$x_0 = 1 > \frac{4 + 3\sqrt{3}}{(2 + \sqrt{3})^2} = x_2.$$
Giả sử khẳng định đúng với mọi $n$ từ $0$ đến $k$. Ta sẽ chứng minh $x_{2k+2} > x_{2k+4}$. Thật vậy, ta có:
$$x_{2k+1} = \frac{2}{x_{2k}} + \frac{\sqrt{3}}{x_{2k}^2} < \frac{2}{x_{2k+2}} + \frac{\sqrt{3}}{x_{2k+2}^2} = x_{2k+3}.$$
Suy ra:
$$x_{2k+2} = \frac{2}{x_{2k+1}} + \frac{\sqrt{3}}{x_{2k+1}^2} > \frac{2}{x_{2k+3}} + \frac{\sqrt{3}}{x_{2k+3}^2} = x_{2k+4}.$$
Vậy khẳng định trên đúng với mọi $n$, nghĩa là $1 = x_0 > x_2 > x_4 > \dots > x_{2n} > \dots > 0$.

Từ $\lim\limits_{n \to \infty} x_n = \sqrt{3}$ suy ra $\lim\limits_{n \to \infty} x_{2n} = \sqrt{3}$. Điều này không thể được do dãy $(x_{2n})$ giảm và bị chặn trên bởi $1$.

**Kết luận:** Dãy $(x_n)$ không có giới hạn hữu hạn.

*Nhận xét (Nguyễn Văn Mậu):* Nhiều bạn học sinh THPT chuyên trên cả nước có lời giải tốt cho bài này.

## Bài T6/263

**Đề bài.** Tìm các giá trị $a, b$ nguyên sao cho hai trong số các nghiệm thực của phương trình sau có tích là một số nguyên khác $1$:
$$x^4 + ax^3 + bx^2 + ax + 1 = 0 \qquad (1)$$

**Lời giải** *(của bạn Hoàng Ngọc Minh, 8C, THCS Việt Trì, Phú Thọ)*.

Giả sử $a, b$ là các số nguyên mà phương trình $(1)$ có hai nghiệm thực $u, v$ thỏa mãn $u \cdot v \in \mathbb{Z}$, $u \cdot v \ne 1$.

Ta nhận xét rằng nếu $x$ là nghiệm của phương trình $(1)$ thì $x \ne 0$ và $\dfrac{1}{x}$ cũng là nghiệm của phương trình đó. Như vậy phương trình $(1)$ có bốn nghiệm là $u, v, \dfrac{1}{u}$ và $\dfrac{1}{v}$. Theo định lí Viét ta có:
$$u + v + \frac{1}{u} + \frac{1}{v} = \frac{(u + v)(uv + 1)}{uv} = -a \qquad (2)$$
và
$$uv + \frac{v}{u} + \frac{u}{v} + \frac{1}{uv} + 2 = uv + \frac{(u + v)^2 + 1}{uv} = b \qquad (3)$$

Ta sẽ chứng minh $uv = -1$.

*Phản chứng:* Giả sử $uv \ne -1$. Từ $(2)$ và $(3)$ ta suy ra $u + v$ hữu tỉ và $(u + v)^2 \in \mathbb{Z}$ nên $(u + v) \in \mathbb{Z}$ và cả hai $(u + v)$, $(u + v)^2 + 1$ đều chia hết cho $uv$. Nhưng $\big((u + v), (u + v)^2 + 1\big) = 1$, nên suy ra hoặc $uv = 1$ hoặc $uv = -1$. Điều này mâu thuẫn với $uv \ne \pm 1$. Vậy $uv = -1$ và do đó $a = 0$, $b = -(u + v)^2 - 2 \le -2$.

Ngược lại nếu $a = 0, b \in \mathbb{Z}, b \le -2$, phương trình $(1)$ trở thành $x^4 + bx^2 + 1 = 0$. Phương trình này có hai nghiệm
$$u = \sqrt{\frac{-b + \sqrt{b^2 - 4}}{2}}, \qquad v = -\sqrt{\frac{-b - \sqrt{b^2 - 4}}{2}}$$
thỏa mãn $uv = -1 \in \mathbb{Z}$, $uv \ne 1$.

Như vậy các số nguyên $a, b$ cần tìm là $a = 0, b \in \mathbb{Z}, b \le -2$.

*Nhận xét (Nguyễn Minh Đức):* Trong tổng số $106$ bạn gửi lời giải, có $55$ bạn giải đúng.

## Bài T7/263

**Đề bài.** Cho tam giác $ABC$. Tìm điều kiện cần và đủ đối với đường thẳng $d$ để ba đường thẳng đối xứng với $d$ qua các trục $BC, CA, AB$ là đồng qui.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/giai-t7-263.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/263">
  <figcaption>Hình vẽ Bài T7/263</figcaption>
</figure>

**Lời giải.** Ta sẽ chứng minh ba đường thẳng $d_1, d_2, d_3$ đối xứng với $d$ tương ứng qua các trục $BC, CA, AB$ là đồng qui khi và chỉ khi $d$ đi qua trực tâm $H$ của $\triangle ABC$.

**Điều kiện đủ.** Giả sử $d$ đi qua trực tâm $H$ của $\triangle ABC$. Gọi $A', B', C'$ là các điểm đối xứng của $H$ qua các trục $BC, CA, AB$ theo thứ tự. Dễ dàng thấy $A', B'$ và $C'$ nằm trên đường tròn $(O)$ ngoại tiếp $\triangle ABC$. Gọi $I$ là giao điểm của $d_1$ và $d_3$.

Ta sẽ chỉ ra rằng $I$ phải nằm trên đường tròn $(O)$. Nếu $I$ trùng với $A'$ thì $I$ thuộc $(O)$. Xét $I$ khác $A'$. Qua phép đối xứng trục $BC$ vectơ $\overrightarrow{IA'}$ biến thành $\overrightarrow{I_1 H}$, qua phép đối xứng trục $AB$ vectơ $\overrightarrow{I_1 H}$ biến thành $\overrightarrow{I_2 C'}$. Gọi $\alpha$ là góc không tù tạo bởi $2$ đường thẳng $BC$ và $BA$. Dễ thấy $\triangle A'BC'$ và $\triangle IBI_2$ đều là tam giác cân tại $B$ và $\angle A'BC' = 2\alpha = \angle IBI_2 \implies \triangle BA'I = \triangle BC'I_2 \implies \angle BIA' = \angle BI_2 C'$ và $\angle BA'I = \angle BC'I_2$. Từ đó: nếu $I$ nằm trong góc $A'BC'$ thì $\angle A'IC' = 180^\circ - 2\alpha$, còn nếu $I$ nằm ngoài góc $A'BC'$ thì $\angle A'IC' = 2\alpha$. Trong cả hai trường hợp đó, do $\angle A'BC' = 2\alpha$ nên $4$ điểm $A', B, C', I$ đều nằm trên đường tròn $(O)$.

Nếu $I$ nằm trên đường tròn $(O)$ thì $\angle B'HI_1 = \angle BHE = \angle BC'I = \angle BB'I$ suy ra đường thẳng đối xứng với $d$ qua trục $AC$ chính là $B'I$. Vậy $d_1, d_2, d_3$ đồng qui ở $I$.

**Điều kiện cần** *(của bạn Trần Tất Đạt, 11B toán, ĐHKHTN–ĐHQGHN)*. Xét đường thẳng $d$ tùy ý. Gọi $d'$ là đường thẳng qua $H$ và song song với $d$ và $I$ là giao điểm ba đường thẳng đối xứng với $d'$ qua các trục $BC, CA, AB$. Nếu $h$ là khoảng cách từ $H$ tới $d$ thì do phép đối xứng trục bảo tồn khoảng cách giữa các đường thẳng cho nên ba đường thẳng đối xứng với $d$ qua các trục $BC, CA, AB$ sẽ cách đều $I$ một khoảng bằng $h$. Do đó để ba đường thẳng đối xứng với $d$ qua các trục $BC, CA, AB$ đồng qui (giả sử tại $P$) mà nếu $h \ne 0$ thì từ $P$ ta dựng được $3$ tiếp tuyến phân biệt với đường tròn $(I, h) \implies$ mâu thuẫn. Vậy $h = 0 \implies d$ đi qua điểm $H$.

*Nhận xét (Vũ Đình Hòa):* Nhiều bạn giải rất dài hoặc quên chứng minh một trong hai chiều. Các bạn có lời giải đầy đủ và chặt chẽ: Trần Tất Đạt, Đỗ Đức Nhật Quang (Hà Nội), Phùng Văn Thắng (Nam Định), Hà Xuân Giáp (Thanh Hóa), Võ Dung Hòa (Khánh Hòa), Đinh Thanh Thường (Nghệ An), Phạm Đức Hiệp, Phạm Gia Vĩnh Anh (Hải Phòng).

## Bài T8/263

**Đề bài.** Cho tứ diện $ABCD$. Tìm những điểm $M$ sao cho các trọng tâm của các tứ diện $MBCD, MCDA, MDAB, MABC$ cách đều tâm hình cầu ngoại tiếp tứ diện $ABCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/giai-t8-263.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/263">
  <figcaption>Hình vẽ Bài T8/263</figcaption>
</figure>

**Lời giải 1.** Gọi $G$ và $O$ lần lượt là trọng tâm tứ diện $ABCD$ và tâm hình cầu ngoại tiếp tứ diện đó; $A', B', C'$ và $D'$ lần lượt là trọng tâm các tứ diện $MBCD, MCDA, MDAB$ và $MABC$. Bằng cách đặt $\overrightarrow{OM} + 4\overrightarrow{OG} = \vec{v}$ $(1)$ ta được $4\overrightarrow{OA'} = \vec{v} - \overrightarrow{OA}$. Tương tự, ta được các đẳng thức:
$$4\overrightarrow{OA'} + \overrightarrow{OA} = 4\overrightarrow{OB'} + \overrightarrow{OB} = 4\overrightarrow{OC'} + \overrightarrow{OC} = 4\overrightarrow{OD'} + \overrightarrow{OD} = 4\overrightarrow{OG} + \overrightarrow{OM} = \vec{v} \qquad (2)$$
Từ đó suy ra:
$$\begin{aligned}
OA' = OB' = OC' = OD' &\iff (\vec{v} - \overrightarrow{OA})^2 = (\vec{v} - \overrightarrow{OB})^2 = (\vec{v} - \overrightarrow{OC})^2 = (\vec{v} - \overrightarrow{OD})^2 \\
&\iff \vec{v}\cdot\overrightarrow{OA} = \vec{v}\cdot\overrightarrow{OB} = \vec{v}\cdot\overrightarrow{OC} = \vec{v}\cdot\overrightarrow{OD} \\
&\iff \vec{v}\cdot\overrightarrow{DA} = \vec{v}\cdot\overrightarrow{DB} = \vec{v}\cdot\overrightarrow{DC} = 0 \\
&\iff \vec{v} = \vec{0}
\end{aligned}$$
(vì $3$ vectơ $\overrightarrow{DA}, \overrightarrow{DB}$ và $\overrightarrow{DC}$ không đồng phẳng).

Từ đó $\overrightarrow{OM} = -4\overrightarrow{OG}$ $(3) \iff \overrightarrow{GM} = 5\overrightarrow{GO}$ hay $M = V_G^5(O)$ $(4)$.

Vậy có duy nhất một điểm $M$ thỏa mãn điều kiện của bài toán, xác định bởi hệ thức vectơ $(4)$.

**Lời giải 2.** Chứng minh như phần đầu của lời giải 1, ta thu được các đẳng thức vectơ $(2)$. Các đẳng thức $(2)$ chứng tỏ rằng cả $5$ đoạn thẳng $AA', BB', CC', DD'$ và $MG$ đều đồng qui ở một điểm $P$ thỏa mãn $\vec{v} = 5\overrightarrow{OP}$, điểm $P$ này chia trong các đoạn thẳng trên theo tỉ số số học $k = 4$.

Như vậy, phép vị tự $V_P^{-1/4}$ tâm $P$, hệ số $-\dfrac{1}{4}$ biến tứ diện $ABCD$ thành tứ diện $A'B'C'D'$; do đó, biến tâm $O$ của mặt cầu ngoại tiếp $ABCD$ thành tâm $O'$ của mặt cầu ngoại tiếp $A'B'C'D'$ nghĩa là, nếu $OA = OB = OC = OD = R$ thì $O'A' = O'B' = O'C' = O'D' = \dfrac{R}{4}$. Từ đó suy ra, muốn cho $A', B', C'$ và $D'$ cách đều $O$, cần và đủ là $O$ và $O'$ trùng nhau ở điểm $P \implies$ điểm $O$ chia trong đoạn $MG$ theo tỉ số đại số $(MG, O) = -4$, nghĩa là ta được $(3)$ hoặc $(4)$, đpcm.

**Nhận xét** *(Nguyễn Đăng Phát)*: Bài toán T8/263 là biến thể của bài T10/233 (11/1996) và có thể tổng quát hóa cho một hệ $n$ điểm $\{A_1, A_2, \dots, A_n\}$ cùng thuộc một mặt cầu. Bạn Hoàng Minh Sơn (Nghệ An) cũng đưa ra lời giải ngắn gọn dựa trên $OA' = OB' = OC' = OD' \iff AA' = BB' = CC' = DD' \iff P \equiv O$.

## Bài L1/263

**Đề bài.** Một con lắc lò xo, gồm một vật nặng bằng sắt khối lượng $m_1 = 200\,\text{g}$ gắn vào một lò xo khối lượng không đáng kể có độ cứng $k = 25\,\text{N/m}$, có thể dao động không ma sát trên một trục $x'x$ nằm ngang. Gắn vật nặng $m_1$ nói trên với một nam châm nhỏ khối lượng $m_2 = 50\,\text{g}$ (phương bắc – nam của nam châm dọc theo trục $x'x$), rồi đẩy khối hai vật $m_1 + m_2$ ra khỏi vị trí cân bằng một đoạn $x_0 = 1\,\text{cm}$ và thả cho chúng dao động không có vận tốc ban đầu.

1) Tìm phương trình dao động của chúng, giả thiết chúng luôn luôn gắn chặt với nhau. Tìm biểu thức của lực tác dụng vào $m_2$ (theo phương chuyển động).

2) Biết rằng lực từ do nam châm $m_2$ tác dụng lên $m_1$ không vượt quá trị số $0{,}1\,\text{N}$. Với $x_0$ như thế nào thì $m_2$ luôn luôn gắn với $m_1$.

3) Đút một ống dây dẫn mà hai đầu nối với nhau thành mạch kín vào trục $x'x$ sao cho khối $m_1 + m_2$ dao động vào ra ống dây mà không bị vướng và giữ cố định ống dây. Khi đó dao động của con lắc lò xo sẽ xảy ra như thế nào? Giải thích tại sao? Bỏ qua tác dụng của từ trường Trái Đất.

**Hướng dẫn giải** *(Mai Anh)*.

1) Xét các lực tác dụng lên hệ hai vật $m_1 + m_2$ theo phương chuyển động. Chọn gốc tọa độ $O$ là vị trí cân bằng. Áp dụng định luật II Niutơn ta có phương trình $ma = -kx$, với $m = m_1 + m_2$, suy ra $x'' + \dfrac{k}{m}x = 0$.

Phương trình dao động có dạng $x = A\sin(\omega t + \varphi)$ với $\omega = \sqrt{\dfrac{k}{m_1 + m_2}} = 10\,\text{rad/s}$.

Lấy gốc thời gian ($t = 0$) là lúc thả vật: $x_0 = A\sin\varphi$; $v_0 = 0 = \omega A\cos\varphi$. Từ đó tìm được $\varphi = \dfrac{\pi}{2}$; $A = x_0 \implies x = x_0\sin\!\left(\omega t + \dfrac{\pi}{2}\right) \implies x = \sin\!\left(10t + \dfrac{\pi}{2}\right)\ (\text{cm})$ $(1)$.

Theo phương trình chuyển động, nam châm $m_2$ hút vật $m_1$ bằng lực từ $F'_0$, do đó theo định luật III Niutơn, vật $m_1$ hút $m_2$ bằng lực $F_0 = -F'_0$. Nam châm $m_2$ có gia tốc:
$$a_2 = -\omega^2 x = -\omega^2 x_0\sin\!\left(10t + \frac{\pi}{2}\right) = -\sin\!\left(10t + \frac{\pi}{2}\right)\ (\text{m/s}^2).$$
Biểu thức của lực tác dụng vào $m_2$ theo phương chuyển động:
$$F_0 = m_2 a_2 = -m_2 \omega^2 x_0\sin\!\left(10t + \frac{\pi}{2}\right) \implies F_0 = -0{,}05\sin\!\left(10t + \frac{\pi}{2}\right)\ (\text{N}) \qquad (2)$$

2) Muốn cho $m_2$ luôn luôn gắn với $m_1$, phải có:
$$m_2 \omega^2 x_0 \le 0{,}1 \implies x_0 \le \frac{0{,}1}{m_2 \omega^2} = 0{,}02\,\text{m} \implies x_0 \le 2\,\text{cm}.$$

3) Nam châm dao động vào ra ống dây làm cho từ thông gửi qua ống dây biến thiên, do đó trong ống dây xuất hiện dòng điện cảm ứng; theo định luật Lenxơ dòng điện này có tác dụng chống lại nguyên nhân sinh ra nó, tức là chống lại chuyển động của nam châm. Do đó dao động của hệ vật $m_1 + m_2$ tắt dần và cuối cùng chúng dừng lại.

## Bài L2/263

**Đề bài.** Đồng vị phóng xạ Radi ${}^{226}_{88}\text{Ra}$ có chu kì bán rã $T = 1570$ năm, phóng xạ hạt $\alpha$ và biến đổi thành hạt nhân con $X$.

1) Viết phương trình phản ứng. Xác định hạt nhân $X$. Tính độ phóng xạ của $3\,\text{g}$ rađi sau $785$ năm.

2) Phản ứng trên tỏa một năng lượng là $2{,}7\,\text{MeV}$. Giả sử ban đầu hạt nhân rađi đứng yên. Tìm động năng của hạt $\alpha$ và của hạt nhân con sau phản ứng. Coi khối lượng hạt nhân bằng số khối.

**Hướng dẫn giải** *(Mai Anh)*.

1) Phương trình phản ứng:
$${}^{226}_{88}\text{Ra} \longrightarrow {}^{4}_{2}\text{He} + {}^{A}_{Z}X.$$
Áp dụng định luật bảo toàn số khối và bảo toàn điện tích tìm được $Z = 86; A = 222$. Đó là hạt nhân Radon ${}^{222}_{86}\text{Rn}$.

Sau thời gian $t = 785\text{ năm} = \dfrac{T}{2}$, độ phóng xạ là:
$$H = \frac{H_0}{2^{t/T}} = \frac{H_0}{\sqrt{2}}, \quad \text{với } H_0 = \lambda N_0 = \frac{0{,}693 \cdot 3 N_A}{T \cdot 226}, \quad T = 1570 \cdot 365 \cdot 86400\,\text{s}.$$
Từ đó $H = 7{,}91 \cdot 10^{10}\,\text{Bq} \approx 2{,}14\,\text{Ci}$.

2) Áp dụng định luật bảo toàn động lượng và bảo toàn năng lượng:
$$\begin{cases} W_\alpha + W_X = 2{,}7\,\text{MeV} & (1) \\ \vec{p}_\alpha + \vec{p}_X = \vec{0} \implies m_\alpha W_\alpha = m_X W_X & (2) \end{cases}$$
Thay số, từ $(1)$ và $(2)$ tìm được: $W_\alpha = 2{,}65\,\text{MeV}$; $W_X \approx 0{,}05\,\text{MeV}$.

## Cuộc thi giải toán kỉ niệm 35 năm tạp chí THVTT

### Bài T5/THCS

**Đề bài.** Tìm tất cả các số nguyên tố $p$ sao cho $2^{11p} - 2$ chia hết cho $11p$.

*Đặng Hùng Thắng (Hà Nội)*

**Lời giải.** Giả sử $p$ là số cần tìm, ta có $2^{11p} \equiv 2 \pmod{p}$ $(1)$. Áp dụng định lí Fermat đối với số nguyên tố $p$, ta lại có $2^{11p} = (2^{11})^p \equiv 2^{11} \pmod{p}$ $(2)$. Từ $(1)$ và $(2)$ suy ra $p$ là ước số của $2^{11} - 2 = 2046 = 2 \cdot 3 \cdot 11 \cdot 31$. Mà $p$ là số nguyên tố nên $p \in \{2, 3, 11, 31\}$.

1) $p = 2$. Ta có $2^{22} \equiv 2 \pmod{22}$. Suy ra $2^{21} \equiv 1 \pmod{22} \equiv 1 \pmod{11}$ $(3)$. Ta lại có $2^{10} \equiv 1 \pmod{11}$ $(4)$ nên $2^{20} = (2^{10})^2 \equiv 1 \pmod{11}$, suy ra $2^{21} \equiv 2 \pmod{11}$, mâu thuẫn với $(3)$. Vậy $p = 2$ bị loại.

2) $p = 3$. Từ $(4)$ ta có $2^{32} = (2^{10})^3 \cdot 2^2 \equiv 4 \pmod{11}$. Do đó $2^{32} \not\equiv 1 \pmod{11}$ suy ra $2^{32} \not\equiv 1 \pmod{33}$, và $2^{33} \not\equiv 2 \pmod{33}$. Vậy $p = 3$ bị loại.

3) $p = 11$. Ta có:
$$2^{11p} - 2 = 2^{121} - 2 = 2\big((2^{30})^4 - 1\big) = 2\big((2^{30})^2 + 1\big)(2^{30} + 1)(2^5 + 1)(2^{10} - 2^5 + 1)(2^5 - 1)(2^{10} + 2^5 + 1).$$
Thay $2^5$ bằng $32$ và kết hợp với $(4)$, suy ra trong tích này chỉ có nhân tử $2^5 + 1$ là chia cho $11$ được $3$ còn các nhân tử khác đều không chia hết cho $11$, nên tích không chia hết cho $11p = 121$. Vậy $p = 11$ bị loại.

4) $p = 31$. Ta cần kiểm tra xem $2^{340} \equiv 1 \pmod{341}$ hay không. Từ $(4)$, suy ra $2^{340} = (2^{10})^{34} \equiv 1 \pmod{11}$ $(5)$. Ta lại có $2^5 \equiv 1 \pmod{31}$ nên $2^{340} = (2^5)^{68} \equiv 1 \pmod{31}$. Kết hợp điều này với $(5)$ suy ra điều cần kiểm tra là đúng (vì $11$ và $31$ đều là số nguyên tố).

Vậy số nguyên tố cần tìm là $p = 31$. *(Bản in gốc ghi nhầm $p = 3$ ở dòng kết luận.)*

*Nhận xét (Đặng Viễn):* Có $79$ bài giải trong đó có $48$ bài giải đúng.

### Bài T6/THCS

**Đề bài.** Cho đường tròn tâm $O$ bán kính $R$ và hai điểm $A, B$ nằm ngoài đường tròn sao cho $OA = 2R$. Tìm điểm $M$ trên đường tròn để $MA + 2MB$ đạt giá trị nhỏ nhất.

*Văn Như Cương (Hà Nội)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/giai-t6-thcs.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T6/THCS">
  <figcaption>Hình vẽ Bài T6/THCS</figcaption>
</figure>

**Lời giải.** Gọi $N$ là trung điểm $CO$ (với $C$ là giao điểm của đoạn $OA$ với đường tròn). Suy ra:
$$\frac{ON}{OM} = \frac{OM}{OA} = \frac{1}{2}.$$
Do đó $\triangle ONM \sim \triangle OMA$ (c.g.c). Từ đó $AM = 2MN$.

Ta có:
$$MA + 2MB = 2(MN + MB) \ge 2BN.$$
Vậy $MA + 2MB$ đạt giá trị nhỏ nhất bằng $2BN$, lúc đó $M$ chính là giao điểm của $BN$ với đường tròn đã cho.

*Nhận xét (Vũ Kim Thủy):* Chứng minh trên không phụ thuộc vào vị trí của điểm $B$.

### Bài T5/THPT

**Đề bài.** Chứng minh rằng tồn tại dãy vô hạn $(p_n)$ ($n = 1, 2, 3, \dots$) các số nguyên tố phân biệt có tính chất $p_n \equiv 1 \pmod{1999^n}$ với mọi $n = 1, 2, 3, \dots$

*Đặng Hùng Thắng (Hà Nội)*

**Lời giải** *(của bạn Nguyễn Trung Lập, 11A1, PTTH chuyên Vĩnh Phúc)*.

Để cho gọn kí hiệu $p = 1999$ ($p$ là số nguyên tố). Xét dãy $A_n = 2^{p^n} - 1$ ($n \in \mathbb{N}^*$).
$$A_n = A_{n-1}\left[\sum_{i=0}^{p-1}\left(2^{p^{n-1}}\right)^i\right] = A_{n-1} \cdot B_{n-1}.$$
Giả sử $p_n$ là ước nguyên tố của $B_{n-1}$. Ta chứng minh $A_{n-1} \not\vdots\, p_n$.

Thật vậy nếu trái lại đặt $a = 2^{p^{n-1}}$ ta có $a \equiv 1 \pmod{p_n} \implies B_{n-1} = \sum_{i=0}^{p-1} a^i \equiv p \equiv 0 \pmod{p_n}$. Vậy $p = p_n$. Tức là $a \equiv 1 \pmod{p}$. Nhưng $a = 2^{p^{n-1}} \equiv 2 \pmod{p}$ (do định lí Phecma). Mâu thuẫn này chứng tỏ $A_{n-1} \not\vdots\, p_n$.

Vì $A_n \,\vdots\, A_m$ nếu $n > m$ nên ta suy ra với mọi $n > m$ thì $p_n \mid A_n$ và $p_n \nmid A_m$. Nói riêng $(p_n)$ là dãy các số nguyên tố phân biệt.

Tiếp theo ta chứng minh $(p_n)$ là dãy cần tìm. Thật vậy do $p_n \mid A_n$ nên $2^{p^n} \equiv 1 \pmod{p_n}$. Gọi $h_n$ là số nguyên dương nhỏ nhất để $2^{h_n} \equiv 1 \pmod{p_n}$. Ta có:
$$\begin{cases} h_n \mid p^n & (*) \\ h_n \mid p_n - 1 & (**) \end{cases}$$
Từ $(*)$ suy ra $h_n = p^k$ với $k \le n$. Nếu $k < n$ thì $2^{h_n} - 1 = 2^{p^k} - 1 = A_k \not\vdots\, p_n$, do đó $k = n$ tức là $h_n = p^n$.

Từ $(**)$ suy ra $p_n \equiv 1 \pmod{p^n}$ với mọi $n$. Bài toán được giải xong.

*Nhận xét (Đặng Hùng Thắng):* Có không ít bạn giải sai bài toán này; lưu ý không được sử dụng mệnh đề Dirichlet trong các kì thi học sinh giỏi.

### Bài T6/THPT

**Đề bài.** Cho tam giác $ABC$ có ba góc nhọn. Chứng minh rằng có thể tìm được một điểm $D$ trong không gian sao cho: (1) $ABCD$ là một tứ diện có các đường cao đồng qui (tứ diện trực tâm); (2) Tồn tại tam giác có độ dài ba cạnh bằng $DA, DB, DC$ và có diện tích bằng diện tích tam giác $ABC$.

*Nguyễn Đăng Phát (Hà Nội)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/giai-t6-thpt.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T6/THPT">
  <figcaption>Hình vẽ Bài T6/THPT</figcaption>
</figure>

**Lời giải 1.** Thực chất đây là một bài toán dựng hình trong không gian: Dựng một điểm $D$ trong không gian, $D \notin \text{mp}(ABC)$ đồng thời thỏa mãn hai điều kiện $(1)$ và $(2)$ của bài toán đặt ra.

Dễ thấy rằng: $ABCD$ là một tứ diện trực tâm khi và chỉ khi hình chiếu (vuông góc) $H$ của $D$ trên mặt phẳng $(ABC)$ là trực tâm của tam giác $ABC$; nói khác đi là $D \in (\Delta)$, $\Delta \perp \text{mp}(ABC)$, $\Delta \cap (ABC) = H$ là trực tâm của $\triangle ABC$.

$ABCD$ là tứ diện trực tâm $\iff DA^2 + BC^2 = DB^2 + CA^2 = DC^2 + AB^2$. Đặt $BC = a, CA = b, AC = c$ *(bản in ghi $AC=c$, tức $AB=c$)*, $DA = x, DB = y$ và $DC = z$ thì:
$$x^2 + a^2 = y^2 + b^2 = z^2 + c^2 \qquad (1)$$
Kí hiệu $\mathcal{T}(x, y, z)$ là tam giác có độ dài các cạnh là $x, y, z$ và giả sử tồn tại $\mathcal{T}(x, y, z)$ mà diện tích $s(\mathcal{T}) = s(ABC)$, sử dụng công thức Hêrông, điều kiện đó trở thành:
$$(x^2 + y^2 + z^2)^2 - 2(x^4 + y^4 + z^4) = (a^2 + b^2 + c^2)^2 - 2(a^4 + b^4 + c^4) \qquad (2)$$
Như vậy bài toán tìm điểm $D$ qui về tìm nghiệm của hệ phương trình $3$ ẩn $x, y, z$ thỏa mãn $(1)$ và $(2)$ sao cho $DA = x > HA$:
$$\begin{cases} x^2 + a^2 = y^2 + b^2 = z^2 + c^2 \quad (\text{đặt là } t) \\ x^2 + y^2 + z^2 = a^2 + b^2 + c^2 \end{cases}$$
với $x > \sqrt{4R^2 - a^2}$ (vì $AH^2 + BC^2 = 4R^2$) $\implies t = \dfrac{2}{3}(a^2 + b^2 + c^2)$.

Từ đó ta được $x = k m_a$, $y = k m_b$ và $z = k m_c$, trong đó $k = \dfrac{2}{\sqrt{3}} = \dfrac{2\sqrt{3}}{3}$ và $m_a, m_b, m_c$ là độ dài các đường trung tuyến ứng với ba cạnh $BC = a, CA = b, AB = c$ của tam giác $ABC$.

*Nhận xét:* Vì $m_a, m_b$ và $m_c$ luôn biểu thị độ dài các cạnh của một tam giác $\mathcal{T}_0$ nào đó có diện tích $s(\mathcal{T}_0) = \dfrac{3}{4}s(ABC)$ nên suy ra tam giác $\mathcal{T}(x, y, z)$ đồng dạng với tam giác $\mathcal{T}_0(m_a, m_b, m_c)$ với tỉ số đồng dạng $k = \dfrac{2}{\sqrt{3}}$, và do đó $s(\mathcal{T}) = s(ABC)$.

Điểm $D$ được xác định trên đường thẳng $\Delta$ nói trên bởi khoảng cách $DH = h$, thỏa mãn hệ thức:
$$h^2 = DA^2 - HA^2 = x^2 - (4R^2 - a^2) = t - 4R^2 = \frac{2}{3}(a^2 + b^2 + c^2 - 6R^2).$$
Vậy $DH = h = \sqrt{\dfrac{2}{3}(a^2 + b^2 + c^2 - 6R^2)}$. Biểu thức này dựng được bằng thước và compa, chú ý rằng $a^2 + b^2 + c^2 > 6R^2$.

*Biện luận:* Điểm $D \in (\Delta)$ tồn tại khi và chỉ khi $x = DA > HA$ ($\implies y > HB, z > HC$), cũng tức là $h^2 > 0$, hay là:
$$\begin{aligned}
a^2 + b^2 + c^2 > 6R^2 &\iff \sin^2 A + \sin^2 B + \sin^2 C > \frac{3}{2} \\
&\iff \cos 2A + \cos 2B + \cos 2C < 0 \qquad (*) \\
&\iff \cos A \cos B \cos C > -\frac{1}{4} \qquad (**)
\end{aligned}$$
Vì $ABC$ là một tam giác nhọn, nên điều kiện $(*)$ được thỏa mãn.

**Lời giải 2** *(của Chu Việt Tuân, 11A1, PTTH Phan Bội Châu, Vinh, Nghệ An)*.

Gọi $(\Delta)$ là đường thẳng vuông góc với mặt phẳng của tam giác $ABC$ tại trực tâm $H$ của nó. Vì tam giác $ABC$ có ba góc nhọn nên $H$ nằm trong $\triangle ABC$, do đó $\dfrac{2}{\sqrt{3}} m_a > m_a = AM > AH \implies$ luôn tồn tại điểm $D$ trên $(\Delta)$ sao cho $AD = \dfrac{2}{\sqrt{3}} m_a$.

1) Khi đó tứ diện $ABCD$ có các cặp cạnh đối vuông góc đôi một, suy ra các đường cao của nó đồng qui.

2) Từ $\overrightarrow{BC}\cdot\overrightarrow{DA} = \overrightarrow{CA}\cdot\overrightarrow{DB} = \overrightarrow{AB}\cdot\overrightarrow{DC} = 0$ suy ra $DA^2 + BC^2 = DB^2 + CA^2 = DC^2 + AB^2$; rồi từ $DA = \dfrac{2}{\sqrt{3}}m_a$ suy ra ngay $DB = \dfrac{2}{\sqrt{3}}m_b$, $DC = \dfrac{2}{\sqrt{3}}m_c$. Như vậy ta được:
$$\frac{DA}{m_a} = \frac{DB}{m_b} = \frac{DC}{m_c} = \frac{2}{\sqrt{3}}.$$
Mặt khác theo phần đầu của Nhận xét nêu trên ta suy ra $DA, DB$ và $DC$ là độ dài ba cạnh của một tam giác $(\mathcal{T})$ nào đó có diện tích bằng diện tích tam giác $ABC$. Vậy điểm $D$ (và điểm $D'$ đối xứng với $D$ qua mặt phẳng $ABC$) thỏa mãn điều kiện bài toán đặt ra. Đó là đ.p.c.m.

*Nhận xét (Nguyễn Đăng Phát):* Có $51$ bạn tham gia giải nhưng $12$ bạn giải sai; nhiều bạn quên biện luận sử dụng giả thiết tam giác $ABC$ nhọn.

*Ghi chú về đề thi giải toán 35 năm THVTT:* Bài T3/THCS và T4/THPT của tác giả Trần Nam Dũng (TP Hồ Chí Minh). Bài T4/THCS của tác giả Nguyễn Đăng Phát (Hà Nội). Bài T3/THPT của tác giả Trần Xuân Đáng (Nam Định).
