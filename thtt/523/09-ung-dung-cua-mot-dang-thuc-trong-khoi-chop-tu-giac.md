---
layout: thtt_article
title: "Ứng dụng của một đẳng thức trong khối chóp tứ giác"
slug: "09-ung-dung-cua-mot-dang-thuc-trong-khoi-chop-tu-giac"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Lê Thế Thông (GV THPT Lê Quảng Chí, TX. Kỳ Anh, Hà Tĩnh)"
issue: 523
month: 1
year: 2021
magazine_pages: "31–36"
pages: "31–36"
lang: vi
permalink: /thtt/523/09-ung-dung-cua-mot-dang-thuc-trong-khoi-chop-tu-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/photos/sec-thpt-qg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

Trong các đề thi THPT Quốc gia và thi chọn học sinh giỏi bạn đọc thường gặp các bài toán về tỉ số thể tích. Với khối chóp tam giác ta có một kết quả thường được sử dụng như một công cụ đắc lực mà dưới đây chúng tôi có đề cập đến nhưng kết quả đó không còn đúng cho khối chóp tứ giác. Do đó việc tính tỉ số thể tích hay tính thể tích thông qua tỉ số thể tích đối với khối chóp tứ giác là khó khăn. Trong bài viết này, chúng tôi trình bày một đẳng thức đẹp có ý nghĩa như một chiếc chìa khóa để mở cánh cửa của bài toán tỉ số thể tích khối chóp tứ giác. Sau đây là đẳng thức đó.

## I. Một đẳng thức đẹp

*Cho khối chóp tứ giác $S.ABCD$ có đáy $ABCD$ là hình bình hành. Mặt phẳng $(\alpha)$ cắt các đoạn thẳng $SA, SB, SC, SD$ lần lượt tại bốn điểm $A', B', C', D'$ khác với $S$. Khi đó*
$$\frac{SA}{SA'} + \frac{SC}{SC'} = \frac{SB}{SB'} + \frac{SD}{SD'} \quad (*).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-09-1.svg' | relative_url }}" alt="Khối chóp tứ giác S.ABCD bị cắt bởi mặt phẳng (α)">
</figure>

**Chứng minh.**

**Cách 1.** Sử dụng tỉ số thể tích. Đầu tiên ta nhắc lại kết quả thường dùng cho khối chóp tam giác mà việc chứng minh nó xin nhường cho bạn đọc.

**Bổ đề 1.** *Cho khối chóp tam giác $S.ABC$. Trên các đoạn thẳng $SA, SB, SC$ lần lượt lấy ba điểm $A', B', C'$ khác với $S$. Khi đó*
$$\frac{V_{S.A'B'C'}}{V_{S.ABC}} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC}.$$

*Chứng minh đẳng thức.* Áp dụng bổ đề 1 ta có:
$$\frac{V_{S.A'B'D'}}{V_{S.ABD}} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SD'}{SD}, \qquad \frac{V_{S.C'B'D'}}{V_{S.CBD}} = \frac{SC'}{SC} \cdot \frac{SB'}{SB} \cdot \frac{SD'}{SD} \quad (1).$$

Từ đó suy ra:
$$\frac{V_{S.A'B'D'}}{V_{S.C'B'D'}} = \frac{SA'}{SA} \cdot \frac{SC}{SC'} \Rightarrow \frac{V_{S.A'B'C'D'}}{V_{S.C'B'D'}} = \frac{SA' \cdot SC + SA \cdot SC'}{SA \cdot SC'} \quad (2).$$

Tương tự:
$$\frac{V_{S.B'A'C'}}{V_{S.BAC}} = \frac{SB'}{SB} \cdot \frac{SA'}{SA} \cdot \frac{SC'}{SC}, \qquad \frac{V_{S.D'A'C'}}{V_{S.DAC}} = \frac{SD'}{SD} \cdot \frac{SA'}{SA} \cdot \frac{SC'}{SC} \quad (3).$$

Từ đó suy ra:
$$\frac{V_{S.B'A'C'}}{V_{S.D'A'C'}} = \frac{SB'}{SB} \cdot \frac{SD}{SD'} \Rightarrow \frac{V_{S.A'B'C'D'}}{V_{S.D'A'C'}} = \frac{SB' \cdot SD + SB \cdot SD'}{SB \cdot SD'} \quad (4).$$

Mặt khác từ (1) và (3) ta suy ra:
$$\frac{V_{S.C'B'D'}}{V_{S.D'A'C'}} = \frac{SB'}{SB} \cdot \frac{SA}{SA'} \quad (5).$$

Từ (2), (4) và (5) ta thu được:
$$\frac{SA' \cdot SC + SA \cdot SC'}{SA \cdot SC'} \cdot \frac{SB'}{SB} \cdot \frac{SA}{SA'} = \frac{SB' \cdot SD + SB \cdot SD'}{SB \cdot SD'}$$
$$\Leftrightarrow \frac{SA' \cdot SC + SA \cdot SC'}{SA' \cdot SC'} = \frac{SB' \cdot SD + SB \cdot SD'}{SB' \cdot SD'} \Leftrightarrow \frac{SA}{SA'} + \frac{SC}{SC'} = \frac{SB}{SB'} + \frac{SD}{SD'}.$$

**Cách 2.** Sử dụng điều kiện đồng phẳng. Trước hết ta chứng minh bổ đề sau.

**Bổ đề 2.** *Nếu $\overrightarrow{SA} = x\overrightarrow{SB} + y\overrightarrow{SC} + z\overrightarrow{SD}$ với mọi $S$ và $A, B, C, D$ đồng phẳng thì $x + y + z = 1$.*

*Chứng minh bổ đề.* Ta có $A, B, C, D$ đồng phẳng khi các vectơ $\overrightarrow{AB}, \overrightarrow{AC}, \overrightarrow{AD}$ đồng phẳng. Lúc đó tồn tại duy nhất cặp số $m, n$ sao cho $\overrightarrow{AB} = m\overrightarrow{AC} + n\overrightarrow{AD}$. Do đó với mọi điểm $S$ ta có:
$$\overrightarrow{SB} - \overrightarrow{SA} = m(\overrightarrow{SC} - \overrightarrow{SA}) + n(\overrightarrow{SD} - \overrightarrow{SA}) \Leftrightarrow (m + n - 1)\overrightarrow{SA} = -\overrightarrow{SB} + m\overrightarrow{SC} + n\overrightarrow{SD}.$$

Với $m + n - 1 = 0$ thì $\overrightarrow{SB} = m\overrightarrow{SC} + n\overrightarrow{SD}$. Suy ra $\overrightarrow{SB}, \overrightarrow{SC}, \overrightarrow{SD}$ đồng phẳng hay $S, B, C, D$ đồng phẳng. Điều này là mâu thuẫn. Vậy $m + n - 1 \ne 0$, lúc đó:
$$(m + n - 1)\overrightarrow{SA} = -\overrightarrow{SB} + m\overrightarrow{SC} + n\overrightarrow{SD} \Leftrightarrow \overrightarrow{SA} = \frac{-1}{m + n - 1}\overrightarrow{SB} + \frac{m}{m + n - 1}\overrightarrow{SC} + \frac{n}{m + n - 1}\overrightarrow{SD}.$$
Đặt $x = \dfrac{-1}{m + n - 1}$; $y = \dfrac{m}{m + n - 1}$; $z = \dfrac{n}{m + n - 1}$ thì $x + y + z = 1$.

*Chứng minh đẳng thức.* Vì $ABCD$ là hình bình hành nên $\overrightarrow{AC} = \overrightarrow{AB} + \overrightarrow{AD}$. Khi đó với mọi điểm $S$ ta có:
$$\overrightarrow{SC} - \overrightarrow{SA} = \overrightarrow{SB} - \overrightarrow{SA} + \overrightarrow{SD} - \overrightarrow{SA} \Leftrightarrow \overrightarrow{SA} = \overrightarrow{SB} - \overrightarrow{SC} + \overrightarrow{SD}$$
$$\Leftrightarrow \frac{SA}{SA'}\overrightarrow{SA'} = \frac{SB}{SB'}\overrightarrow{SB'} - \frac{SC}{SC'}\overrightarrow{SC'} + \frac{SD}{SD'}\overrightarrow{SD'}.$$
Áp dụng bổ đề 2 ta có điều phải chứng minh.

## II. Thí dụ áp dụng

**Thí dụ 1.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $N$ là trung điểm của $SA$. Trên các cạnh $SB, SD$ lấy các điểm $M, P$ sao cho $3\overrightarrow{SM} = 2\overrightarrow{SB}$, $\overrightarrow{PD} = -2\overrightarrow{PS}$. Mặt phẳng $(MNP)$ cắt $SC$ tại $Q$. Khi đó, tỉ lệ thể tích giữa hai khối chóp $S.MNPQ$ và $S.ABCD$ là bao nhiêu?*

**A.** $\dfrac{1}{5}$. &emsp; **B.** $\dfrac{1}{9}$. &emsp; **C.** $\dfrac{1}{10}$. &emsp; **D.** $\dfrac{1}{3}$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-09-2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1">
</figure>

Theo đẳng thức $(*)$ ta có:
$$\frac{SC}{SQ} + \frac{SA}{SN} = \frac{SB}{SM} + \frac{SD}{SP} \Rightarrow \frac{SC}{SQ} = \frac{5}{2}.$$
Do đó $\dfrac{SQ}{SC} = \dfrac{2}{5}$. Ta có:
$$\frac{V_{S.MNP}}{V_{S.BAD}} = \frac{SM}{SB} \cdot \frac{SN}{SA} \cdot \frac{SP}{SD} = \frac{1}{9}, \qquad \frac{V_{S.MPQ}}{V_{S.BDC}} = \frac{SM}{SB} \cdot \frac{SP}{SD} \cdot \frac{SQ}{SC} = \frac{4}{45}.$$
Từ đó suy ra:
$$V_{S.MNPQ} = V_{S.MNP} + V_{S.MPQ} = \frac{1}{5} \cdot \frac{V_{S.ABCD}}{2} = \frac{1}{10}V_{S.ABCD}.$$
Vậy $\dfrac{V_{S.MNPQ}}{V_{S.ABCD}} = \dfrac{1}{10}$. **Chọn C.**

**Thí dụ 2.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật $AB = 2a$, $AD = a$. $SA$ vuông góc với đáy và $SA = a\sqrt{3}$. Điểm $N$ thuộc cạnh $SC$ sao cho $SN = \dfrac{3}{4}SC$. Gọi $G$ là trọng tâm của tam giác $SBD$. Mặt phẳng $(\alpha)$ đi qua $GN$ và song song với $BD$ chia khối chóp thành hai khối đa diện $(H)$ và $(H')$, trong đó $(H)$ là khối đa diện chứa đỉnh $S$. Tính thể tích $V$ của khối đa diện $(H')$.*

**A.** $V = \dfrac{\sqrt{3}}{5}a^3$. &emsp; **B.** $V = \dfrac{\sqrt{3}}{9}a^3$. &emsp; **C.** $V = \dfrac{4\sqrt{3}}{15}a^3$. &emsp; **D.** $V = \dfrac{7\sqrt{3}}{15}a^3$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-09-3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2">
</figure>

Thể tích khối chóp $S.ABCD$ là $V_{S.ABCD} = \dfrac{1}{3}SA \cdot AB \cdot AD = \dfrac{2\sqrt{3}}{3}a^3$. Gọi $B', D', A'$ lần lượt là giao điểm của mặt phẳng $(\alpha)$ với các đoạn $SB, SD, SA$. Vì $BD \parallel (\alpha)$ nên $(\alpha)$ cắt $(SBD)$ theo giao tuyến $B'D'$ song song với $BD$. Do đó $\dfrac{SB'}{SB} = \dfrac{SD'}{SD} = \dfrac{SG}{SO} = \dfrac{2}{3}$ với $O$ là tâm của hình chữ nhật $ABCD$. Theo đẳng thức $(*)$ ta có
$$\frac{SA}{SA'} + \frac{SC}{SN} = \frac{SB}{SB'} + \frac{SD}{SD'} \Rightarrow \frac{SA}{SA'} = \frac{5}{3}.$$
Do đó: $\dfrac{SA'}{SA} = \dfrac{3}{5}$. Ta có:
$$\frac{V_{S.NA'D'}}{V_{S.CAD}} = \frac{SN}{SC} \cdot \frac{SA'}{SA} \cdot \frac{SD'}{SD} = \frac{3}{10}, \qquad \frac{V_{S.NA'B'}}{V_{S.CAB}} = \frac{SN}{SC} \cdot \frac{SA'}{SA} \cdot \frac{SB'}{SB} = \frac{3}{10}.$$
Từ đó suy ra:
$$V_{S.ND'A'B'} = V_{S.NA'D'} + V_{S.NA'B'} = \frac{3}{5} \cdot \frac{V_{S.ABCD}}{2} = \frac{3}{10}V_{S.ABCD} = \frac{\sqrt{3}}{5}a^3.$$
Vậy $V_{(H')} = V_{S.ABCD} - V_{S.ND'A'B'} = \dfrac{7\sqrt{3}}{15}a^3$. **Chọn D.**

**Thí dụ 3.** *Cho hình chóp tứ giác đều $S.ABCD$, đáy là hình vuông cạnh $a$. Mặt phẳng $(P)$ qua $A$ và vuông góc với $SC$ cắt các đoạn $SB, SC, SD$ lần lượt tại $B', C', D'$. Tính thể tích $V$ của khối chóp $S.AB'C'D'$ biết rằng $\dfrac{SD'}{SD} = \dfrac{2}{3}$.*

**A.** $V = \dfrac{7}{2}a^3$. &emsp; **B.** $V = \dfrac{28}{3}a^3$. &emsp; **C.** $V = 14a^3$. &emsp; **D.** $V = \dfrac{\sqrt{6}}{18}a^3$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-09-4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3">
</figure>

Vì $BD \perp (SAC)$ nên $BD \perp SC$. Do đó $BD \parallel (P)$. Từ đó suy ra $(P)$ cắt $(SBD)$ theo giao tuyến $B'D'$ song song với $BD$. Do đó $\dfrac{SB'}{SB} = \dfrac{SD'}{SD} = \dfrac{2}{3}$.

Theo đẳng thức $(*)$ thì $\dfrac{SA}{SA} + \dfrac{SC}{SC'} = \dfrac{SB}{SB'} + \dfrac{SD}{SD'} \Rightarrow \dfrac{SC}{SC'} = 2$. Do đó $\dfrac{SC'}{SC} = \dfrac{1}{2}$ hay $C'$ là trung điểm cạnh $SC$. Ta có:
$$\frac{V_{S.AD'C'}}{V_{S.ADC}} = \frac{SA}{SA} \cdot \frac{SD'}{SD} \cdot \frac{SC'}{SC} = \frac{1}{3}, \qquad \frac{V_{S.AB'C'}}{V_{S.ABC}} = \frac{SA}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC} = \frac{1}{3}.$$
Từ đó suy ra:
$$V_{S.AB'C'D'} = V_{S.AD'C'} + V_{S.AB'C'} = \frac{2}{3} \cdot \frac{V_{S.ABCD}}{2} = \frac{1}{3}V_{S.ABCD}.$$

Mặt khác, trong tam giác $SAC$ có $AC'$ vừa là đường cao vừa là trung tuyến nên $SA = AC$. Kéo theo $\triangle SAC$ đều. Từ đó suy ra
$$h = d(S, (ABCD)) = AC\frac{\sqrt{3}}{2} = \frac{a\sqrt{6}}{2}, \qquad V_{S.ABCD} = \frac{1}{3}h \cdot S_{ABCD} = \frac{\sqrt{6}}{6}a^3.$$
Vậy $V_{S.AB'C'D'} = \dfrac{1}{3}V_{S.ABCD} = \dfrac{\sqrt{6}}{18}a^3$. **Chọn D.**

**Thí dụ 4.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật, $SA$ vuông góc với đáy và $SA = a$, $AB = b$, $AD = c$. Gọi $B'$ và $D'$ lần lượt là hình chiếu của $A$ lên các đường thẳng $SB, SD$. Mặt phẳng $(AB'D')$ cắt $SC$ tại $C'$. Tính thể tích khối chóp $S.AB'C'D'$.*

- **A.** $V = \dfrac{a^5 bc(2a^2 + b^2 + c^2)}{6(a^2 + b^2)(a^2 + c^2)(a^2 + b^2 + c^2)}$.
- **B.** $V = \dfrac{a^4(2a^2 + b^2 + c^2)}{(a^2 + b^2)(a^2 + c^2)(a^2 + b^2 + c^2)}$.
- **C.** $V = \dfrac{abc(a^2 + b^2 + c^2)(2a^2 + b^2 + c^2)}{6(a^2 + b^2)(a^2 + c^2)}$.
- **D.** $V = \dfrac{a^5 bc(2a^2 + b^2 + c^2)}{3(a^2 + b^2)(a^2 + c^2)(a^2 + b^2 + c^2)}$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-09-5.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4">
</figure>

Thể tích khối chóp $S.ABCD$ là $V_{S.ABCD} = \dfrac{1}{3}SA \cdot AB \cdot AD = \dfrac{1}{3}abc$.

Trong tam giác vuông $SCD$ (chính xác là $\triangle SAD$) có $SD' \cdot SD = SA^2 \Rightarrow \dfrac{SD'}{SD} = \dfrac{SA^2}{SD^2} = \dfrac{a^2}{a^2 + c^2}$. Trong tam giác vuông $SAB$ có $SB' \cdot SB = SA^2 \Rightarrow \dfrac{SB'}{SB} = \dfrac{SA^2}{SB^2} = \dfrac{a^2}{a^2 + b^2}$.

Theo đẳng thức $(*)$ thì:
$$\frac{SC}{SC'} + 1 = \frac{a^2 + c^2}{a^2} + \frac{a^2 + b^2}{a^2} \Rightarrow \frac{SC'}{SC} = \frac{a^2}{a^2 + b^2 + c^2}.$$

Ta có:
$$\frac{V_{S.AD'C'}}{V_{S.ADC}} = \frac{SA}{SA} \cdot \frac{SD'}{SD} \cdot \frac{SC'}{SC} = \frac{a^4}{(a^2 + c^2)(a^2 + b^2 + c^2)},$$
$$\frac{V_{S.AB'C'}}{V_{S.ABC}} = \frac{SA}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC} = \frac{a^4}{(a^2 + b^2)(a^2 + b^2 + c^2)}.$$

Từ đó suy ra:
$$V_{S.AB'C'D'} = V_{S.AD'C'} + V_{S.AB'C'} = \frac{a^4}{a^2 + b^2 + c^2}\left(\frac{1}{a^2 + b^2} + \frac{1}{a^2 + c^2}\right) \cdot \frac{V_{S.ABCD}}{2} = \frac{a^5 bc(2a^2 + b^2 + c^2)}{6(a^2 + b^2)(a^2 + c^2)(a^2 + b^2 + c^2)}.$$
**Chọn A.**

**Thí dụ 5.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành, thể tích là $V$. Gọi $M$ là trung điểm cạnh $SA$, $N$ là điểm nằm trên cạnh $SB$ sao cho $SN = 2NB$. Mặt phẳng $(\alpha)$ di động qua các điểm $M, N$ và cắt các cạnh $SC, SD$ lần lượt tại hai điểm phân biệt $K, Q$. Tính giá trị lớn nhất của thể tích khối chóp $S.MNKQ$.*

**A.** $\dfrac{V}{2}$. &emsp; **B.** $\dfrac{V}{3}$. &emsp; **C.** $\dfrac{3V}{4}$. &emsp; **D.** $\dfrac{2V}{3}$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-09-6.svg' | relative_url }}" alt="Hình vẽ Thí dụ 5">
</figure>

Đặt $\dfrac{SQ}{SD} = x$ ($x > 0$). Sử dụng đẳng thức $(*)$ thu được:
$$\frac{SC}{SK} + 2 = \frac{3}{2} + \frac{1}{x} \quad (6) \Rightarrow \frac{SK}{SC} = \frac{2x}{2 - x}.$$

Ta có:
$$\frac{V_{S.MNQ}}{V_{S.ABD}} = \frac{SM}{SA} \cdot \frac{SN}{SB} \cdot \frac{SQ}{SD} = \frac{x}{3}, \qquad \frac{V_{S.KNQ}}{V_{S.CBD}} = \frac{SK}{SC} \cdot \frac{SN}{SB} \cdot \frac{SQ}{SD} = \frac{4x^2}{3(2 - x)}.$$

Từ đó suy ra:
$$V_{S.MNKQ} = V_{S.MNQ} + V_{S.KNQ} = \frac{3x^2 + 2x}{3(2 - x)} \cdot \frac{V_{S.ABCD}}{2} = \frac{3x^2 + 2x}{6(2 - x)}V.$$

Do đó: $\dfrac{V_{S.MNKQ}}{V} = \dfrac{3x^2 + 2x}{6(2 - x)}$. Vì $\dfrac{SC}{SK} \ge 1$ nên từ (6) suy ra $0 < x \le \dfrac{2}{3}$. Xét hàm số $f(x) = \dfrac{3x^2 + 2x}{6(2 - x)}$ trên $\left(0; \dfrac{2}{3}\right]$. Ta có:
$$f'(x) = \frac{-3x^2 + 12x + 4}{6(2 - x)^2}, \qquad f'(x) = 0 \Leftrightarrow x = \frac{6 - 4\sqrt{3}}{3},\; x = \frac{6 + 4\sqrt{3}}{3}.$$

Bảng biến thiên của $f(x)$ trên $\left(0; \dfrac{2}{3}\right]$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-09-7.svg' | relative_url }}" alt="Bảng biến thiên của f(x) trong Thí dụ 5">
</figure>

Vậy $\max_{\left(0; \frac{2}{3}\right]} f(x) = f\left(\dfrac{2}{3}\right) = \dfrac{1}{3}$. **Chọn B.**

**Thí dụ 6.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Trên các đoạn thẳng $SA, SC$ lần lượt lấy các điểm $A', C'$ sao cho $\dfrac{SA'}{SA} = \dfrac{1}{3}$, $\dfrac{SC'}{SC} = \dfrac{1}{5}$. Mặt phẳng $(\alpha)$ đi qua $A'C'$ và cắt các đoạn $SB, SD$ lần lượt tại $B', D'$. Khi đó, tỷ lệ thể tích giữa khối chóp $S.A'B'C'D'$ và $S.ABCD$ nhỏ nhất là bao nhiêu?*

**A.** $\dfrac{1}{60}$. &emsp; **B.** $\dfrac{1}{30}$. &emsp; **C.** $\dfrac{4}{15}$. &emsp; **D.** $\dfrac{\sqrt{15}}{16}$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-09-8.svg' | relative_url }}" alt="Hình vẽ Thí dụ 6">
</figure>

Đặt $\dfrac{SD'}{SD} = x$ ($0 < x \le 1$). Sử dụng đẳng thức $(*)$ ta có:
$$\frac{SB}{SB'} + \frac{1}{x} = 3 + 5 \Rightarrow \frac{SB'}{SB} = \frac{x}{8x - 1}.$$

Lúc đó,
$$\frac{V_{S.A'B'D'}}{V_{S.ABD}} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SD'}{SD} = \frac{x^2}{3(8x - 1)}, \qquad \frac{V_{S.C'B'D'}}{V_{S.CBD}} = \frac{SC'}{SC} \cdot \frac{SB'}{SB} \cdot \frac{SD'}{SD} = \frac{x^2}{5(8x - 1)}.$$

Từ đó suy ra:
$$V_{S.A'B'C'D'} = V_{S.A'B'D'} + V_{S.C'B'D'} = \frac{8x^2}{15(8x - 1)} \cdot \frac{V_{S.ABCD}}{2} = \frac{4x^2}{15(8x - 1)}V_{S.ABCD}.$$

Do đó $\dfrac{V_{S.A'B'C'D'}}{V_{S.ABCD}} = \dfrac{4x^2}{15(8x - 1)}$. Xét hàm số $g(x) = \dfrac{4x^2}{15(8x - 1)}$ trên $(0; 1]$ (chính xác trên $\left(\dfrac{1}{8}; 1\right]$). Ta có
$$g'(x) = \frac{32x^2 - 8x}{15(8x - 1)^2}, \qquad g'(x) = 0 \Leftrightarrow x = 0,\; x = \frac{1}{4}.$$

Bảng biến thiên của $g(x)$ trên $(0; 1]$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-09-9.svg' | relative_url }}" alt="Bảng biến thiên của g(x) trong Thí dụ 6">
</figure>

Vậy $\min_{(0; 1]} g(x) = g\left(\dfrac{1}{4}\right) = \dfrac{1}{60}$. **Chọn A.**

## III. Bài tập tự luyện

**1.** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thoi. Lấy các điểm $N, M$ theo thứ tự thuộc $SC, SD$ sao cho $5\overrightarrow{SN} = 2\overrightarrow{SC}$, $\overrightarrow{MS} = -\overrightarrow{MD}$. Mặt phẳng $(AMN)$ cắt $SB$ tại $P$. Tỉ số thể tích $k$ giữa hai khối chóp $S.AMNP$ và $S.ABCD$ là bao nhiêu?

**A.** $k = \dfrac{2}{5}$. &emsp; **B.** $k = \dfrac{7}{15}$. &emsp; **C.** $k = \dfrac{2}{15}$. &emsp; **D.** $k = \dfrac{7}{30}$.

**2.** Cho hình chóp $S.ABCD$, có đáy $ABCD$ là hình bình hành. Gọi $M, N$ là các điểm thỏa mãn $\overrightarrow{SM} = \dfrac{1}{2}\overrightarrow{SA}$; $\overrightarrow{SN} = \dfrac{1}{3}\overrightarrow{SC}$. Một mặt phẳng đi qua $M, N$ cắt $SB, SD$ lần lượt tại $P, Q$. Gọi $V, V'$ lần lượt là thể tích các khối chóp $S.ABCD$ và $S.MPNQ$. Giá trị nhỏ nhất của $\dfrac{V'}{V}$ là:

**A.** $\dfrac{1}{15}$. &emsp; **B.** $\dfrac{5}{48}$. &emsp; **C.** $\dfrac{2}{15}$. &emsp; **D.** $\dfrac{5}{24}$.

**3.** Cho hình chóp $S.ABCD$, có đáy $ABCD$ là hình bình hành. Gọi $M, N$ lần lượt là trung điểm của $SA, SC$. Mặt phẳng chứa $MN$ cắt các cạnh $SB, SD$ lần lượt tại $P, Q$. Đặt $\dfrac{SP}{SB} = x$. Với giá trị nào của $x$ được liệt kê ở bốn phương án A, B, C, D dưới đây thì $V_{S.MPNQ} = \dfrac{1}{6}V_{S.ABCD}$?

**A.** $x = \dfrac{1}{3}$. &emsp; **B.** $x = \dfrac{2}{3}$. &emsp; **C.** $x = \dfrac{1}{6}$. &emsp; **D.** $x = \dfrac{1}{4}$.

**4.** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $M$ là trung điểm của $SC$. Mặt phẳng chứa $AM$ cắt $SB, SD$ lần lượt tại $E, F$. Gọi $V, V'$ lần lượt là thể tích các khối chóp $S.ABCD$ và $S.AEMF$. Giá trị nhỏ nhất của $\dfrac{V'}{V}$ là:

**A.** $\dfrac{1}{5}$. &emsp; **B.** $\dfrac{3}{8}$. &emsp; **C.** $\dfrac{1}{3}$. &emsp; **D.** $\dfrac{1}{2}$.
