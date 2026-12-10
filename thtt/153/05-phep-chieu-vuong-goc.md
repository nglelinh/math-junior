---
layout: thtt_article
title: "Phép chiếu vuông góc"
slug: "05-phep-chieu-vuong-goc"
section: "Phương pháp giải toán"
author: "Lê Trần Chính"
issue: 153
month: "1–2"
year: 1987
magazine_pages: "11–12"
lang: vi
permalink: /thtt/153/05-phep-chieu-vuong-goc/
---

Bài báo này sẽ giới thiệu với bạn đọc phương pháp dùng phép chiếu vuông góc để giải toán.

Ta nhắc lại (mà không chứng minh) một số tính chất thường dùng của phép chiếu vuông góc:

- **(a)** Trong phép chiếu vuông góc lên mặt phẳng $(R)$; $AB$ có hình chiếu là $A'B'$ thì $A'B' \le AB$. Dấu đẳng thức xảy ra khi và chỉ khi $AB \parallel (R)$ hoặc $AB \subset (R)$.
- **(b)** Trong phép chiếu vuông góc lên mặt phẳng $(P)$; đa giác lồi $\mu$ với diện tích $S$, có hình chiếu là đa giác lồi $\mu'$ với diện tích $S'$ thì:
  $$S' = S\cos\alpha,$$
  trong đó $\alpha$ là góc tạo bởi mặt phẳng của đa giác với mặt phẳng $(P)$.
- **(c)** Phép chiếu vuông góc bảo tồn tỉ số các đoạn thẳng cùng phương.

Sau đây là các bài toán với qui ước: mệnh đề «Trong phép chiếu vuông góc lên mặt phẳng $(R)$ điểm $A$ có hình chiếu là $A'$» được ký hiệu $A \xmapsto{(R)} A'$.

## Bài toán 1

**Đề bài.** Cho tứ diện $ABCD$. Mặt phẳng phân giác của nhị diện cạnh $AB$ cắt $CD$ tại $E$. Chứng minh rằng:

$$S_{\triangle ABC} : S_{\triangle ABD} = EC : ED.$$

*Lời giải.* Chọn phép chiếu vuông góc có phương chiếu là $AB$ còn mặt phẳng chiếu là mặt phẳng $(P)$ tùy ý vuông góc với $AB$.

Ta có:

$$A \xmapsto{(P)} A', \qquad B \xmapsto{(P)} A', \qquad C \xmapsto{(P)} C', \qquad D \xmapsto{(P)} D'.$$

Theo tính chất (c) ta có:

$$EC : ED = E'C' : E'D'. \tag{1}$$

Hạ $CI \perp AB,\; DH \perp AB$. Vì $I \in AB$ nên $I \xmapsto{(P)} A'$; $H \in AB$ nên $H \xmapsto{(P)} A'$. Vì $(P) \perp AB$ nên $CI \parallel (P),\; DH \parallel (P)$.

Theo tính chất (a) ta có $CI = C'A',\; DH = D'A'$.

Vậy:

$$S_{\triangle ABC} : S_{\triangle ABD} = \left(\frac{CI \cdot AB}{2}\right) : \left(\frac{DH \cdot AB}{2}\right) = CI : DH = C'A' : D'A'. \tag{2}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-05-h1.svg' | relative_url }}" alt="Hình Bài toán 1: Chiếu vuông góc tứ diện ABCD lên mặt phẳng vuông góc với AB">
  <figcaption>Hình Bài toán 1</figcaption>
</figure>

Vì $(P) \perp AB$ nên $\widehat{C'A'D'}$ là góc phẳng của nhị diện cạnh $AB$ và do mặt phẳng $AEB$ là mặt phẳng phân giác của góc nhị diện đó nên $A'E'$ chính là đường phân giác của góc $C'A'D'$.

Theo tính chất của đường phân giác trong một tam giác ta có:

$$C'A' : D'A' = E'C' : E'D'. \tag{3}$$

Từ (1), (2) và (3) ta có:

$$S_{\triangle ABC} : S_{\triangle ABD} = EC : ED \qquad (\text{đpcm}).$$

## Bài toán 2

**Đề bài.** Cho tứ diện $ABCD$. Chứng minh rằng tổng của $2$ trong $3$ tích $AB \cdot CD;\; BC \cdot DA;\; CA \cdot BD$ lớn hơn tích thứ $3$.

**Bổ đề.** Trên mặt phẳng cho bốn điểm $A, B, C, D$ ta có:

$$AB \cdot CD + BC \cdot DA \ge AC \cdot BD.$$

*Chứng minh bổ đề.* Đặt $AB = a,\; BC = b,\; CD = c,\; DA = d,\; AC = e,\; BD = f$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-05-h2.svg' | relative_url }}" alt="Hình Bổ đề Bài toán 2: Tứ giác ABCD và điểm M chứng minh bất đẳng thức Ptolemy">
  <figcaption>Hình Bổ đề Bài toán 2</figcaption>
</figure>

Chọn điểm $M$ trong mặt phẳng tứ giác sao cho $\widehat{ABM} = \widehat{DBC}$ và $\widehat{BAM} = \widehat{BDC}$.

Khi đó $\triangle ABM \sim \triangle DBC$ và $\frac{AB}{AM} = \frac{BD}{DC} \implies AM = \frac{ac}{f}$ (1).

Tương tự: $\frac{BM}{AB} = \frac{BC}{BD} \implies BM = \frac{ab}{f}$ (2).

Từ (1) và (2) ta có $\frac{AM}{BM} = \frac{c}{b}$.

Nhưng $\widehat{ABD} = \widehat{MBC}$ (3) nên từ (2) và (3) ta có:

$$\triangle ABD \sim \triangle MBC \implies \frac{MC}{AD} = \frac{BC}{BD} \implies MC = \frac{AD \cdot BC}{BD} = \frac{db}{f}. \tag{4}$$

Xét tam giác $AMC$. Từ (1) và (4) ta có:

$$AM + MC \ge AC \iff \frac{ac + bd}{f} \ge e \iff ac + bd \ge ef.$$

*Giải bài toán 2.* Ta chứng minh $AB \cdot CD \le BC \cdot DA + CA \cdot BD$ (hai trường hợp còn lại chứng minh tương tự; do bốn điểm không đồng phẳng nên dấu bằng không xảy ra).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-05-h3.svg' | relative_url }}" alt="Hình Bài toán 2: Chiếu tứ diện ABCD lên mặt phẳng (P) chứa CD và song song AB">
  <figcaption>Hình Bài toán 2</figcaption>
</figure>

Xét $(P)$ là mặt phẳng chứa $CD$ và song song với $AB$. Xét phép chiếu vuông góc lên mặt phẳng $(P)$:

$$A \xmapsto{(P)} A', \qquad B \xmapsto{(P)} B', \qquad C \xmapsto{(P)} C, \qquad D \xmapsto{(P)} D.$$

Do $AB \parallel (P)$ nên $AB = A'B'$. Theo bổ đề ta có:

$$AB \cdot CD = A'B' \cdot CD \le B'C \cdot DA' + CA' \cdot B'D.$$

Theo tính chất (a) ta có:

$$B'C \le BC, \quad DA' \le DA, \quad CA' \le CA, \quad B'D \le BD.$$

Vậy $AB \cdot CD \le BC \cdot DA + CA \cdot BD$ (và thực tế có dấu bất đẳng thức ngặt do bốn điểm không đồng phẳng) (đpcm).

## Bài toán 3

**Đề bài.** Cho tứ diện $ABCD$ trong đó góc tam diện đỉnh $A$ có ba mặt vuông. Chứng minh rằng nếu mặt $BCD$ làm thành với ba mặt kia các góc $\alpha, \beta, \gamma$ thì:

$$\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1.$$

*Lời giải.* Gọi $A'$ là hình chiếu của $A$ lên mặt phẳng $(BCD)$. Xét phép chiếu vuông góc lên mặt phẳng $(BCD)$ ta có:

$$A \xmapsto{(BCD)} A', \qquad C \xmapsto{(BCD)} C, \qquad D \xmapsto{(BCD)} D.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-05-h4.svg' | relative_url }}" alt="Hình Bài toán 3: Tứ diện vuông ABCD và hình chiếu A' của A lên mặt phẳng (BCD)">
  <figcaption>Hình Bài toán 3</figcaption>
</figure>

Theo tính chất (b) ta có:

$$\cos\alpha \cdot S_{ACD} = S_{A'CD} \tag{1}$$

($\alpha$ là góc giữa $(BCD)$ và $(ACD)$).

Do $\widehat{BAC} = \widehat{BAD} = 1\text{v}$ nên $AB \perp (CDA)$. Xét phép chiếu vuông góc lên mặt phẳng $(ACD)$ ta có:

$$B \xmapsto{(ACD)} A, \qquad C \xmapsto{(ACD)} C, \qquad D \xmapsto{(ACD)} D.$$

Theo tính chất (b) ta có:

$$\cos\alpha \cdot S_{BCD} = S_{ACD}. \tag{2}$$

Từ (1) và (2) ta có:

$$\cos^2\alpha \cdot S_{BCD} = S_{A'CD}.$$

Tương tự:

$$\cos^2\beta \cdot S_{BCD} = S_{A'BD}, \qquad \cos^2\gamma \cdot S_{BCD} = S_{A'BC}.$$

Từ đó ta có:

$$S_{BCD}(\cos^2\alpha + \cos^2\beta + \cos^2\gamma) = S_{A'CD} + S_{A'BD} + S_{A'BC}.$$

Bạn đọc hãy tự chứng minh rằng $A'$ luôn nằm trong tam giác $BCD$. Khi đó:

$$S_{BCD} = S_{A'CD} + S_{A'BD} + S_{A'BC}.$$

Vậy $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$ (đpcm).

## Bài tập

Để kết thúc bài báo xin nêu ra các bài tập:

1. Chứng minh rằng: nếu tứ diện có các mặt tương đương (cùng diện tích) thì các mặt của nó phải bằng nhau.
2. Cho hai đường thẳng $x, y$ trong không gian; $A$ và $B$ là hai điểm cố định trên $x$; $CD$ là đoạn thẳng có độ dài không đổi trượt trên $y$. Tìm vị trí của $CD$ sao cho tổng diện tích các mặt của hình tứ diện $ABCD$ là cực tiểu.
3. Nếu xung quanh một hình vuông diện tích bằng $1$ không ngoại tiếp được một tam giác diện tích nhỏ hơn $2$ thì điều này cũng đúng cho hình chữ nhật.
