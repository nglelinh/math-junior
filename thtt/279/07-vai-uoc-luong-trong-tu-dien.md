---
layout: thtt_article
title: "Vài ước lượng trong tứ diện"
slug: "07-vai-uoc-luong-trong-tu-dien"
section: "Bạn đọc tìm tòi"
author: "Phạm Hồng Quân (12 Toán, THPT Nguyễn Trãi, Hải Dương)"
issue: 279
month: "09"
year: 2000
magazine_pages: "9–10"
pages: "9–10"
lang: vi
permalink: /thtt/279/07-vai-uoc-luong-trong-tu-dien/
---

Một vài ước lượng trong tứ diện ở bài này là sự mô phỏng các ước lượng tương tự đã có trong tam giác mà theo tôi biết thì đây là những phép chứng minh mới và một vài kết quả mới.

Đối với tam giác $ABC$ ta kí hiệu $S$ là diện tích và $BC = a$, $CA = b$, $AB = c$.

Đối với tứ diện $ABCD$ ta kí hiệu:
- $V$ là thể tích; $S(BCD)$ là diện tích của $\triangle BCD$ hoặc viết tắt $S_A = S(BCD)$.
- $S_{\text{tp}} = S_A + S_B + S_C + S_D$.
- $\Sigma = AB + AC + AD + BC + BD + CD$.
- $\mathbf{P} = AB \cdot AC \cdot AD \cdot BC \cdot BD \cdot CD$.
- $(XY)$ là số đo của các nhị diện cạnh $XY$.

Xin bắt đầu với ước lượng liên quan đến diện tích toàn phần.

**Bài toán 1.** *Cho tứ diện $ABCD$. Chứng minh rằng:*
$$\Sigma^2 \ge 12\sqrt{3}\,S_{\text{tp}}. \qquad (1)$$

Để chứng minh ta sử dụng bổ đề quen thuộc sau trong tam giác:

**Bổ đề 1.** *Cho tam giác $ABC$, ta có: $ab + bc + ca \ge 4\sqrt{3}\,S$. Đẳng thức xảy ra $\iff$ tam giác $ABC$ đều.*

*Trở lại bài toán 1.* Áp dụng bổ đề 1 cho các tam giác $BCD, CDA, DAB, ABC$, ta được bốn bất đẳng thức. Cộng theo từng vế của các bất đẳng thức này và rút gọn ta có:
$$(AB + CD)(AC + DB) + (AC + BD)(AD + BC) + (AD + BC)(AB + CD) \ge 4\sqrt{3}\,S_{\text{tp}}$$
$$\implies \frac{1}{3}\bigl((AB + CD) + (AC + BD) + (AD + BC)\bigr)^2 \ge 4\sqrt{3}\,S_{\text{tp}} \implies \Sigma^2 \ge 12\sqrt{3}\,S_{\text{tp}}.$$
Đẳng thức xảy ra $\iff$ Các tam giác $BCD, CDA, DAB, ABC$ đều $\iff$ Tứ diện $ABCD$ là tứ diện đều.

**Bài toán 2.** *Cho tứ diện $ABCD$. Chứng minh rằng:*
$$S_{\text{tp}}^3 \ge 216\sqrt{3}\,V^2. \qquad (2)$$

Để chứng minh ta sử dụng bổ đề quen thuộc sau trong tam giác:

**Bổ đề 2.** *Cho tam giác $ABC$, ta có: $a + b + c \ge 2\sqrt{3\sqrt{3}\,S}$ (tức $(a+b+c)^2 \ge 12\sqrt{3}\,S$). Đẳng thức xảy ra $\iff$ tam giác $ABC$ đều.*

*Trở lại bài toán 2.* Gọi $H$ là hình chiếu của $D$ trên mặt phẳng $(ABC)$. Gọi $E, F, K$ là hình chiếu của $H$ trên các đường thẳng $AB, BC, CA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/279/figures/fig-07-tu-dien-h1.svg' | relative_url }}" alt="Hình 1: Tứ diện ABCD với H là hình chiếu của D trên mặt phẳng (ABC)">
  <figcaption>Hình 1</figcaption>
</figure>

Đặt $DH = h$, $HF = x$, $HK = y$, $HE = z$. Theo định lí Pitago ta có:
$$DF = \sqrt{h^2 + x^2}, \qquad DK = \sqrt{h^2 + y^2}, \qquad DE = \sqrt{h^2 + z^2}.$$
Vậy:
$$S_A + S_B + S_C = \frac{1}{2}(BC\cdot DF + CA\cdot DK + AB\cdot DE) = \frac{1}{2}\left(a\sqrt{h^2 + x^2} + b\sqrt{h^2 + y^2} + c\sqrt{h^2 + z^2}\right)$$
$$= \frac{1}{2}\left(\sqrt{(ah)^2 + (ax)^2} + \sqrt{(bh)^2 + (by)^2} + \sqrt{(ch)^2 + (cz)^2}\right)$$
$$\ge \frac{1}{2}\sqrt{(ah + bh + ch)^2 + (ax + by + cz)^2} = \frac{1}{2}\sqrt{(a+b+c)^2 h^2 + 4\bigl(S(HBC) + S(HCA) + S(HAB)\bigr)^2}$$
$$\ge \frac{1}{2}\sqrt{12\sqrt{3}\,S_D h^2 + 4S_D^2} \quad (\text{Theo bổ đề 2}) = \sqrt{3\sqrt{3}\,S_D h^2 + S_D^2}.$$
Suy ra:
$$(S_A + S_B + S_C)^2 \ge 3\sqrt{3}\,S_D h^2 + S_D^2 \implies S_{\text{tp}}(S_A + S_B + S_C - S_D) \ge 3\sqrt{3}\,S_D h^2$$
$$\implies S_{\text{tp}}(S_A + S_B + S_C - S_D)\cdot 2S_D \ge 54\sqrt{3}\,V^2$$
$$\implies S_{\text{tp}}\left(\frac{S_A + S_B + S_C - S_D + 2S_D}{2}\right)^2 \ge 54\sqrt{3}\,V^2 \implies S_{\text{tp}}^3 \ge 216\sqrt{3}\,V^2.$$
Đẳng thức xảy ra khi và chỉ khi $\dfrac{ax}{ah} = \dfrac{by}{bh} = \dfrac{cz}{ch}$, $\triangle ABC$ đều, $H$ nằm trong $\triangle ABC$, $S_A + S_B + S_C - S_D = 2S_D$, nghĩa là khi và chỉ khi chóp $D.ABC$ là chóp đều và $S_A = S_B = S_C = S_D$, tức là tứ diện $ABCD$ là tứ diện đều.

Các bất đẳng thức $(1)$, $(2)$ đã có trong nhiều tài liệu toán sơ cấp, chẳng hạn báo THTT số 116 tháng 5+6 năm 1980 với bài «Vài ước lượng hình học» của GS Phan Đức Chính. Tuy nhiên các phép chứng minh của $(1)$ và $(2)$ theo tôi là mới.

**Bài toán 3.** *Cho tứ diện $ABCD$. Chứng minh rằng:*
$$\mathbf{P} \ge 72V^2. \qquad (3)$$

Bất đẳng thức $(3)$ mới xuất hiện gần đây trên báo THTT số 271 tháng 1 năm 2000, chứng minh có trong lời giải bài T10/267. BĐT $(3)$ cho phép ta đoán nhận kết quả sau:

**Bài toán 4.** *Cho tứ diện $ABCD$. Chứng minh rằng:*
$$(S_A \cdot S_B \cdot S_C \cdot S_D)^3 \ge \frac{2^{12}}{3^{14}} V^8. \qquad (4)$$

Trước hết ta phát biểu và chứng minh kết quả sau.

**Bổ đề 3.** *Cho tứ diện $ABCD$, ta có:*
$$\prod_{(XY)} \sin(XY) \le \left(\frac{8}{9}\right)^3,$$
*trong tích này $(XY)$ lấy đủ giá trị các góc nhị diện của tứ diện.*

*Chứng minh.* Gọi $H$ là hình chiếu của $D$ trên mặt phẳng $(ABC)$ (xem hình 1). Ta có:
$$\cos^2(BC) + \cos^2(CA) + \cos^2(AB) = \left(\frac{S(HBC)}{S_A}\right)^2 + \left(\frac{S(HCA)}{S_B}\right)^2 + \left(\frac{S(HAB)}{S_C}\right)^2.$$
Áp dụng bất đẳng thức Bunhiacốpxki ta có:
$$\cos^2(BC) + \cos^2(CA) + \cos^2(AB) \ge \frac{\bigl(S(HBC) + S(HCA) + S(HAB)\bigr)^2}{S_A^2 + S_B^2 + S_C^2}$$
$$\implies \cos^2(BC) + \cos^2(CA) + \cos^2(AB) \ge \frac{S_D^2}{S_A^2 + S_B^2 + S_C^2}. \qquad (*)$$
Đẳng thức xảy ra $\iff \begin{cases} \dfrac{S(HBC)}{S_A} = \dfrac{S(HCA)}{S_B} = \dfrac{S(HAB)}{S_C} \\ H \text{ nằm trong tam giác } ABC \end{cases} \iff (BC) = (CA) = (AB)$.

Tương tự như bất đẳng thức $(*)$ ta có $4$ bất đẳng thức đối với các mặt và các góc nhị diện khác. Cộng theo từng vế của $4$ BĐT nói trên ta có:
$$2\sum_{(XY)} \cos^2(XY) \ge \sum_{(A,B,C,D)} \frac{S_A^2}{S_B^2 + S_C^2 + S_D^2},$$
trong tổng này $(A, B, C, D)$ lấy $4$ giá trị hoán vị vòng quanh.

Dễ thấy $\displaystyle \sum_{(A,B,C,D)} \frac{S_A^2}{S_B^2 + S_C^2 + S_D^2} \ge \frac{4}{3}$. Từ đó suy ra:
$$\sum_{(XY)} \cos^2(XY) \ge \frac{2}{3} \implies \sum_{(XY)} \bigl(1 - \sin^2(XY)\bigr) \ge \frac{2}{3} \implies \sum_{(XY)} \sin^2(XY) \le \frac{16}{3}$$
$$\implies 6\sqrt[3]{\prod_{(XY)} \sin(XY)} \le \frac{16}{3} \implies \prod_{(XY)} \sin(XY) \le \left(\frac{8}{9}\right)^3.$$
Đẳng thức xảy ra $\iff$ tất cả các góc nhị diện bằng nhau $\iff$ Tứ diện $ABCD$ là tứ diện đều.

Ta sử dụng bổ đề quen thuộc sau đây:

**Bổ đề 4.** *Cho tứ diện $ABCD$, ta có:*
$$V = \frac{2}{3} \frac{S_C \cdot S_D \cdot \sin(AB)}{AB}.$$

*Trở lại bài toán 4.* Áp dụng bổ đề 4 sáu lần và nhân theo từng vế của các đẳng thức nhận được ta có:
$$V^6 = \frac{\left(\dfrac{2}{3}\right)^6 (S_A \cdot S_B \cdot S_C \cdot S_D)^3 \displaystyle\prod_{(XY)} \sin(XY)}{\mathbf{P}}.$$
Sử dụng kết quả của bài toán 3 và bổ đề 3 ta có:
$$V^6 \le \frac{\left(\dfrac{2}{3}\right)^6 \left(\dfrac{8}{9}\right)^3 (S_A \cdot S_B \cdot S_C \cdot S_D)^3}{72 V^2} \implies V^8 \le \frac{3^{14}}{2^{12}} (S_A \cdot S_B \cdot S_C \cdot S_D)^3 \iff (S_A \cdot S_B \cdot S_C \cdot S_D)^3 \ge \frac{2^{12}}{3^{14}} V^8.$$
Đẳng thức xảy ra $\iff$ Tứ diện $ABCD$ là tứ diện đều.

Các kết quả nhận được trong bổ đề 3 và bài toán 4 theo tôi là mới. Nhờ bất đẳng thức Côsi, ta thấy $(4)$ là sự mở rộng của $(2)$. Nhờ bất đẳng thức quen thuộc $S^3 \le \dfrac{3\sqrt{3}}{64} a^2 b^2 c^2$ đối với tam giác $ABC$ bất kì, ta thấy $(4)$ là sự mở rộng của $(3)$.

Xin mời các bạn giải tiếp một số bài toán sau:

**Bài toán 5.** Cho tứ diện $ABCD$. Chứng minh rằng: $\displaystyle \sum_{(XY)} \sin(XY) \le 4\sqrt{2}$.

**Bài toán 6.** Trong các tứ diện ngoại tiếp một mặt cầu cho trước, hãy tìm tứ diện có diện tích toàn phần nhỏ nhất (nguyên văn in: *lớn nhất*).

**Bài toán 7.** Cho tứ diện $ABCD$. Gọi $R, r$ theo thứ tự là bán kính các mặt cầu ngoại tiếp và nội tiếp. Chứng minh rằng: $\mathbf{P} \ge 24\dfrac{R}{r} V^2$.

**Bài toán 8.** Cho tứ diện $ABCD$ nội tiếp mặt cầu $(O, R)$ và $M$ là một điểm nằm trong tứ diện. Chứng minh rằng:
$$MA \cdot V_{(MBCD)} + MB \cdot V_{(MCDA)} + MC \cdot V_{(MDAB)} + MD \cdot V_{(MABC)} \le \sqrt{R^2 - OM^2} \cdot V_{(ABCD)}.$$

*Cuối cùng xin cảm ơn thầy Nguyễn Minh Hà đã động viên và giúp đỡ nhiều để tôi hoàn thành bài viết này.*
