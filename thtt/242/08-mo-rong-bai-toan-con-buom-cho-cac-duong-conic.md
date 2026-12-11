---
layout: thtt_article
title: "Mở rộng bài toán \"con bướm\" cho các đường cônic"
slug: "08-mo-rong-bai-toan-con-buom-cho-cac-duong-conic"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Lê Hào (Phú Yên)"
issue: 242
month: "08"
year: 1997
magazine_pages: "16, Bìa 3–Bìa 4"
pages: "16, 19–20"
lang: vi
permalink: /thtt/242/08-mo-rong-bai-toan-con-buom-cho-cac-duong-conic/
---

Có lẽ các bạn trẻ yêu toán đều biết đến bài toán "con bướm". Bài toán đó như sau:

**Bài toán 1.** Cho một đường tròn và dây cung $MN$; gọi $I$ là trung điểm của dây đó. Qua $I$ ta kẻ hai dây cung khác nhau $AB$ và $CD$. $AD$ và $BC$ lần lượt cắt $MN$ tại $P$ và $Q$. Chứng minh: $IP = IQ$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-08-con-buom-1.svg' | relative_url }}" alt="Hình 1 — Bài toán con bướm trên đường tròn">
  <figcaption>Hình 1</figcaption>
</figure>

Trong bài báo *"Một số dạng khác của bài toán con bướm"* (THTT – 06 – 1995), bạn Phan Nam Hùng cũng đã có một số tìm tòi mở rộng bài toán "con bướm". Trong bài báo này tôi xin bàn đến vấn đề sau: Nếu thay cho đường tròn trong bài toán "con bướm", ta xét một đường Cônic thì ta sẽ có kết quả gì tương tự kết quả của bài toán "con bướm"? Những kết quả đó có thể mở rộng ra như thế nào?

Để cho tiện tôi xin nêu một số qui ước như sau:
- Hai đường thẳng song song xem như chúng cắt nhau tại một điểm gọi là *điểm vô tận*.
- Hai đường thẳng phân biệt cùng đi qua điểm vô tận thì song song.

Như vậy trong bài viết này ta luôn có thể nói đến "giao" của hai đường thẳng phân biệt. Trước tiên tôi xin giới thiệu một số kiến thức về tứ giác toàn phần.

## I. Thế nào là tứ giác toàn phần?

Trong mặt phẳng, tập hợp gồm bốn đường thẳng trong đó không có ba đường nào cùng đi qua một điểm gọi là *tứ giác toàn phần*. Mỗi một đường thẳng đó gọi là một *cạnh*. Giao điểm của hai cạnh gọi là *đỉnh*. Hai đỉnh không cùng nằm trên một cạnh gọi là *hai đỉnh đối diện*. Mỗi đường thẳng nối hai đỉnh đối diện gọi là *đường chéo*. Ta có:

**Mệnh đề 1.** Trong hình tứ giác toàn phần, cặp đỉnh đối diện nằm trên một đường chéo và cặp giao điểm của đường chéo đó với hai đường chéo còn lại liên hiệp điều hòa với nhau (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-08-con-buom-2.svg' | relative_url }}" alt="Hình 2 — Tứ giác toàn phần và hàng điểm điều hòa">
  <figcaption>Hình 2</figcaption>
</figure>

Trong hình vẽ H.2, tứ giác toàn phần tạo bởi các đường thẳng $BA, BF, CA, CB$ (và $EF$) có các đường chéo $EF, BC$ cắt đường chéo $AD$ (hay $AO$) tại $I, J$. Mệnh đề 1 nói trên khẳng định rằng $(ADIJ) = -1$; vậy chùm $BA, BF, BI, BC$ là chùm điều hòa, do đó nếu gọi $X, Y$ lần lượt là giao điểm của $BI$ với $EC, AC$ thì $(EDCX) = (AFCY) = -1$.

Để chứng minh Mệnh đề 1 ta có thể sử dụng kiến thức về chùm đường thẳng hoặc dùng phương pháp tọa độ. Xin dành việc chứng minh cho các bạn.

## II. Mở rộng bài toán con bướm cho đường Elip

Trong bài báo của mình bạn Phan Nam Hùng đã nêu bài toán tổng quát hơn bài toán "con bướm". Nếu trong bài toán đó ta thay đường tròn bằng một Elip thì ta có:

**Bài toán 2.** Cho Elip $(E)$ và một đường thẳng $(d)$ tùy ý. Một tiếp tuyến song song với $(d)$ tiếp xúc với $(E)$ tại $J$. Đường thẳng nối $J$ với tâm đối xứng của $(E)$ cắt $(d)$ tại $I$. Qua $I$ kẻ $2$ đường thẳng phân biệt cắt $(E)$ lần lượt tại $A, B$ và $C, D$. $AD$ và $BC$ cắt $(d)$ lần lượt tại $P, Q$. Chứng minh rằng $I$ là trung điểm của $PQ$ (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-08-con-buom-3.svg' | relative_url }}" alt="Hình 3 — Mở rộng bài toán con bướm cho Elip (E)">
  <figcaption>Hình 3</figcaption>
</figure>

Trước khi trình bày lời giải bài toán này ta có:

**Định nghĩa.** Cho $(S)$ là một đường cônic, đường thẳng qua $2$ điểm phân biệt $M, N$ cắt $(S)$ tại $X, Y$. Ta nói $M, N$ *liên hợp* với nhau đối với cônic $(S)$ nếu $(MNXY) = -1$.

**Bổ đề.** Cho Elip $(E): \dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ và điểm $M(x_0, y_0)$; khi đó mọi điểm liên hợp với $M$ đối với $(E)$ đều thuộc đường thẳng:
$$\frac{x_0 x}{a^2} + \frac{y_0 y}{b^2} = 1.$$

**Chứng minh.** Gọi $N(x, y)$ là điểm liên hợp với $M$ đối với $(E)$. $MN$ cắt $(E)$ tại hai điểm phân biệt $X, Y$:
$$X\big(x_0 + t_1(x - x_0),\ y_0 + t_1(y - y_0)\big); \qquad Y\big(x_0 + t_2(x - x_0),\ y_0 + t_2(y - y_0)\big)$$
với $t_1, t_2 \in \mathbb{R}$. Ta có:
$$\frac{\overline{MX}}{\overline{MY}} = \frac{t_1}{t_2}, \qquad \frac{\overline{NX}}{\overline{NY}} = \frac{t_1 - 1}{t_2 - 1}.$$
$$(MNXY) = -1 \Leftrightarrow \frac{\overline{MX}}{\overline{MY}} : \frac{\overline{NX}}{\overline{NY}} = -1 \Leftrightarrow \frac{t_1}{t_2} : \frac{t_1 - 1}{t_2 - 1} = -1 \Leftrightarrow t_1 + t_2 = 2t_1 t_2.$$
$X, Y \in (E)$ nên $t_1, t_2$ là nghiệm của phương trình:
$$\frac{[x_0 + t(x - x_0)]^2}{a^2} + \frac{[y_0 + t(y - y_0)]^2}{b^2} = 1.$$
Phương trình này viết lại:
$$\left[\frac{(x - x_0)^2}{a^2} + \frac{(y - y_0)^2}{b^2}\right] t^2 + 2\left(\frac{x_0 x}{a^2} + \frac{y_0 y}{b^2} - \frac{x_0^2}{a^2} - \frac{y_0^2}{b^2}\right) t + \frac{x_0^2}{a^2} + \frac{y_0^2}{b^2} - 1 = 0.$$
Áp dụng định lí Vi-ét ta có:
$$t_1 + t_2 = 2t_1 t_2 \Leftrightarrow \frac{x_0 x}{a^2} + \frac{y_0 y}{b^2} = 1 \quad \text{(đpcm)}.$$

Dựa vào bổ đề trên ta có thể giải Bài toán 2 như sau:

**Lời giải Bài toán 2.** Chọn hệ trục tọa độ để $(E)$ có phương trình $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$. Xét $K$ là giao điểm $AD$ và $BC$, $L$ là giao điểm $BD$ và $AC$. Gọi $X, Y$ lần lượt là giao điểm của $KL$ với $AB, CD$. Xét tứ giác toàn phần tạo bởi $IA, IC, LD, LC$; từ Mệnh đề 1 suy ra $(IXAB) = (IYCD) = -1$. Vậy $I$ liên hợp với $X$ và $Y$ đối với $(E)$. Giả sử $I(x_0, y_0)$, do Bổ đề, $KL$ có phương trình:
$$\frac{x_0 x}{a^2} + \frac{y_0 y}{b^2} = 1 \quad (1).$$
Vì $J$ thuộc $OI$ nên $J(kx_0, ky_0)$ với $k \neq 0$. Gọi $(d')$ là tiếp tuyến với $(E)$ tại $J$; $(d')$ có phương trình:
$$\frac{k x_0 x}{a^2} + \frac{k y_0 y}{b^2} = 1 \quad (2).$$
Từ $(1)$ và $(2)$ suy ra $KL \parallel d'$, do đó $KL \parallel d$.

Vì $(IXAB) = -1$ nên chùm xác định bởi $KI, KA, KB, KL$ là chùm điều hòa. $d \parallel KL$ nên $d$ bị $KA, KB, KI$ chắn thành $2$ đoạn bằng nhau: $IP = IQ$ (đpcm).

**Mệnh đề 2.** Cho $(E)$ là một Elip và $(d)$ là đường thẳng cố định. Giả sử $(m)$ là đường thẳng thay đổi cùng phương với $(d)$ cắt $(E)$ tại $M, N$. Khi đó trung điểm $I$ của $MN$ luôn thuộc một đường thẳng $(\Delta)$ cố định, đi qua tâm đối xứng của $(E)$ (Hình 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-08-con-buom-4.svg' | relative_url }}" alt="Hình 4 — Bài toán con bướm trên Elip với dây cung MN">
  <figcaption>Hình 4</figcaption>
</figure>

**Chứng minh.** Chọn hệ trục tọa độ để $(E)$ có phương trình $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$. Giả sử $(d)$ có phương trình $kx + ly = c$, suy ra $(m)$ có phương trình $kx + ly = d$.
- Nếu $l = 0$ thì $I$ thuộc đường thẳng $y = 0$.
- Nếu $l \neq 0$: Phương trình xác định hoành độ giao điểm của $(m)$ và $(E)$ là:
  $$l^2 b^2 x^2 + a^2(d - kx)^2 = l^2 a^2 b^2 \Leftrightarrow (l^2 b^2 + a^2 k^2)x^2 - 2a^2 d k x + a^2 d^2 - l^2 a^2 b^2 = 0.$$
  $$x_I = \frac{x_M + x_N}{2} = \frac{a^2 d k}{l^2 b^2 + a^2 k^2} = \frac{a^2(k x_I + l y_I)k}{l^2 b^2 + a^2 k^2} \Rightarrow l b^2 x_I - a^2 k y_I = 0.$$
  Vậy $I$ thuộc đường thẳng $(\Delta): l b^2 x - a^2 k y = 0$ (đpcm).

**Nhận xét.** Nếu tiếp tuyến song song với $(d)$ tiếp xúc với $(E)$ tại $J$ thì $J$ thuộc $(\Delta)$.

Từ nhận xét trên ta có bài toán 3 tương tự với bài toán "con bướm". Đây là trường hợp riêng của Bài toán 2:

**Bài toán 3 (Bài toán con bướm Elip).** Cho một đường Elip $(E)$ và hai điểm phân biệt $M, N$ thuộc $(E)$. Qua trung điểm $I$ của $MN$ kẻ $2$ đường thẳng phân biệt cắt $(E)$ lần lượt tại $A, B$ và $C, D$. $AD$ và $BC$ cắt $MN$ lần lượt tại $P, Q$. Chứng minh rằng $I$ là trung điểm của $PQ$ (Hình 4).

## III. Mở rộng bài toán con bướm cho Parabol

Tương tự Mệnh đề 2 bạn dễ dàng kiểm tra mệnh đề sau:

**Mệnh đề 3.** Cho $(P)$ là một parabol và $(d)$ là đường thẳng cố định. Giả sử $(m)$ là đường thẳng thay đổi cùng phương với $(d)$ cắt $(P)$ tại $M, N$. Khi đó trung điểm $I$ của $MN$ luôn thuộc một đường thẳng $(\Delta)$ cố định, cùng phương với trục đối xứng của $(P)$.

Đường thẳng $(\Delta)$ trong Mệnh đề 3 gọi là *đường kính của Parabol $(P)$ liên hợp với phương $(d)$*.

**Bài toán 4.** Cho $(P)$ là Parabol và $(d)$ là đường thẳng cố định. $(\Delta)$ là đường kính của Parabol $(P)$ liên hợp với phương $(d)$; $(\Delta)$ cắt $(d)$ tại $I$. Qua $I$ kẻ $2$ đường thẳng phân biệt lần lượt cắt $(P)$ tại $A, B$ và $C, D$. $AD$ và $BC$ cắt $(d)$ lần lượt tại $P, Q$. Chứng minh rằng $I$ là trung điểm của $PQ$ (Hình 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/242/figures/fig-08-con-buom-5.svg' | relative_url }}" alt="Hình 5 — Mở rộng bài toán con bướm cho Parabol (P)">
  <figcaption>Hình 5</figcaption>
</figure>

Tương tự như bổ đề của Bài toán 2 bạn dễ dàng kiểm tra bổ đề sau:

**Bổ đề.** Cho Parabol $(P): y^2 = 2px$ và điểm $I(x_0, y_0)$; khi đó mọi điểm liên hợp với $I$ đối với $(P)$ đều thuộc đường thẳng:
$$y_0 y = p(x + x_0).$$

Áp dụng Mệnh đề 3 và Bổ đề trên bạn có thể giải Bài toán 4 bằng cách lập luận hoàn toàn tương tự như lời giải Bài toán 2. Khi $(d)$ cắt $(P)$ ta có bài toán tương tự bài toán "con bướm" là trường hợp riêng của Bài toán 4:

**Bài toán 5 (Bài toán con bướm Parabol).** Cho Parabol $(P)$ và hai điểm phân biệt $M, N$ thuộc $(P)$. Qua trung điểm $I$ của $MN$ kẻ $2$ đường thẳng phân biệt cắt $(P)$ lần lượt tại $A, B$ và $C, D$. $AD$ và $BC$ cắt $MN$ lần lượt tại $P, Q$. Chứng minh: $I$ là trung điểm của $PQ$.

## IV. Mở rộng bài toán con bướm cho Hypebol

Bằng cách hoàn toàn tương tự như đối với Elip bạn có thể giải bài toán sau:

**Bài toán 6.** Cho Hypebol $(H)$ và đường thẳng $(d)$ tùy ý. Một tiếp tuyến song song với $(d)$ tiếp xúc với $(H)$ tại $J$. Đường thẳng nối $J$ với tâm đối xứng của $(H)$ cắt $d$ tại $I$. Qua $I$ kẻ $2$ đường thẳng phân biệt cắt $(H)$ lần lượt tại $A, B$ và $C, D$. $AD$ và $BC$ cắt $(d)$ lần lượt tại $P, Q$. Chứng minh: $I$ là trung điểm của $PQ$.

**Bài toán 7 (Bài toán con bướm Hypebol).** Cho Hypebol $(H)$ và hai điểm phân biệt $M, N$ thuộc $(H)$. Qua trung điểm $I$ của $MN$ kẻ $2$ đường thẳng phân biệt cắt $(H)$ lần lượt tại $A, B$ và $C, D$. $AD$ và $BC$ cắt $MN$ lần lượt tại $P, Q$. Chứng minh: $I$ là trung điểm của $PQ$.

Trong các bài toán trên nếu thay các đường Cônic bằng một cặp đường thẳng ta cũng có những bài toán tương tự. Mời các bạn tiếp tục tìm hiểu. Cuối cùng chúc các bạn có nhiều thành công trong học tập.
