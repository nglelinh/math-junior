---
layout: thtt_article
title: "Định nghĩa 3 đường cônic trong mặt phẳng afin"
slug: "06-dinh-nghia-3-duong-conic-trong-mat-phang-afin"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Thúc Hào (Hà Nội)"
issue: 233
month: "11"
year: 1996
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/233/06-dinh-nghia-3-duong-conic-trong-mat-phang-afin/
---

Trong hình học phổ thông, người ta định nghĩa đường elip và hypebol, với $2$ tiêu điểm $F, F'$, và bằng điều kiện là tổng hoặc hiệu của khoảng cách từ điểm $M$ đến $F$ và $F'$ không đổi. Nếu là tổng, quỹ tích của $M$ là đường elip; nếu là hiệu thì quỹ tích của $M$ là đường hypebol. Còn parabol thì là quỹ tích điểm $M$ cách đều một điểm cố định $F$ và đường thẳng cố định $\Delta$. Cũng còn có định nghĩa chung cho $3$ đường, với một tiêu điểm $F$ và đường chuẩn tương ứng $\Delta$. Điều kiện đặt ra là tỉ số $\mu$ của khoảng cách từ $M$ đến $F$ và $\Delta$ phải là hằng số. Quỹ tích của $M$ là elip, hypebol hay parabol là tùy theo $\mu < 1$, $\mu > 1$, hay là $\mu = 1$.

Nhưng trong hình học afin, chúng ta không thể làm như vậy, vì khoảng cách là một khái niệm không có ý nghĩa gì trong hình học afin. Thế cho nên sau đây, ta sẽ dùng diện tích afin (của bình hành hay tam giác), là một bất biến afin, để định nghĩa $3$ cônic.

## I. Định nghĩa đường elip

Cho $3$ điểm $O, A, B$ không thẳng hàng. Ta sẽ gọi là **elip** quỹ tích điểm $M$ sao cho:
$$\overline{OAM}^2 + \overline{OBM}^2 = \overline{OAB}^2, \tag{1}$$
tức là: tổng của bình phương diện tích hai tam giác $MOA, MOB$ bằng bình phương diện tích tam giác $OAB$ (xem Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-06-conic-elip.svg' | relative_url }}" alt="Hình 1 — Định nghĩa đường elip trong mặt phẳng afin">
  <figcaption>Hình 1 — Đường elip với tâm $O$ và hai bán kính liên hợp $OA, OB$</figcaption>
</figure>

Rõ ràng là $A, B$ thuộc đường elip. Còn $O$ là tâm (đối xứng) của elip. Ta hãy tìm phương trình của đường elip.

Ta hãy đặt $x = \overrightarrow{OM}$, $a = \overrightarrow{OA}$, $b = \overrightarrow{OB}$. Lấy diện tích bình hành (gấp đôi) thay diện tích tam giác, phương trình (1) viết được là:
$$[x, a]^2 + [x, b]^2 = [a, b]^2. \tag{2}$$

Đó là phương trình vectơ của đường elip. Muốn có phương trình theo tọa độ, dưới dạng thu gọn, ta hãy dùng $a, b$ làm vectơ cơ sở. Ta đặt:
$$x = \xi a + \eta b. \tag{3}$$

Ta suy ra:
$$\begin{cases} [x, a] = -\eta[a, b] \\ [x, b] = \xi[a, b] \end{cases} \tag{4}$$

Thay vào (2), ta được:
$$\xi^2 + \eta^2 = 1. \tag{5}$$

**Chú ý.** Có thể chứng minh dễ dàng rằng $OA, OB$ là hai bán kính liên hợp, tức $AA', BB'$ là hai đường kính liên hợp của đường elip.

## II. Định nghĩa đường hypebol

Cho ba điểm $O, A, B$ không thẳng hàng. Ta sẽ gọi là **hypebol** quỹ tích điểm $M$ sao cho hiệu số của hai bình phương diện tích của hai tam giác $MOB, MOA$ (theo thứ tự) bằng bình phương diện tích của tam giác $AOB$. Tức là (Hình 2):
$$\overline{OBM}^2 - \overline{OAM}^2 = \overline{OAB}^2. \tag{6}$$

Ta có phương trình vectơ bằng cách đặt $\overrightarrow{OM} = x$, $\overrightarrow{OA} = a$, $\overrightarrow{OB} = b$. Phương trình (6) sẽ viết được là:
$$[x, b]^2 - [x, a]^2 = [a, b]^2. \tag{7}$$

Phương trình theo tọa độ, với cơ sở $\{a, b\}$, sẽ có được, căn cứ vào (4):
$$\xi^2 - \eta^2 = 1. \tag{8}$$

Ta thấy rằng $O$ là tâm của đường hypebol, điểm $A$ thuộc hypebol còn điểm $B$ thì không. Hai đường thẳng chứa $OA$ và $OB$ là hai đường kính liên hợp.

**Chú ý.** Nếu thay điều kiện (6) bằng:
$$\overline{OAM}^2 - \overline{OBM}^2 = \overline{OAB}^2 \tag{6'}$$
thì quỹ tích của $M$ sẽ có phương trình:
$$\xi^2 - \eta^2 = -1. \tag{8'}$$

Đó là đường hypebol liên hợp của đường (8). Nó chứa điểm $B$ mà không chứa điểm $A$. Trong hình vẽ, đường $(H)$ là đường có phương trình (6) còn $(H')$ là đường hypebol liên hợp có phương trình (6').

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-06-conic-hypebol.svg' | relative_url }}" alt="Hình 2 — Đường hypebol (H) và hypebol liên hợp (H')">
  <figcaption>Hình 2 — Hypebol $(H)$ và hypebol liên hợp $(H')$</figcaption>
</figure>

## III. Định nghĩa đường parabol

Cho $3$ điểm không thẳng hàng $O, A, B$. Quỹ tích điểm $M$ ở cùng một phía với $A$ đối với đường thẳng $OB$, sao cho bình phương diện tích tam giác $OMA$ bằng tích số của diện tích $OMB$ với diện tích $OAB$, được gọi là một đường **parabol**. Ta có điều kiện:
$$\overline{OMA}^2 = \overline{OBM} \cdot \overline{OAB}, \tag{9}$$
$A$ và $M$ cùng phía đường thẳng $OB$ (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-06-conic-parabol.svg' | relative_url }}" alt="Hình 3 — Định nghĩa đường parabol trong mặt phẳng afin">
  <figcaption>Hình 3 — Đường parabol qua $O$ với tiếp tuyến $OB$ và phương $OA$</figcaption>
</figure>

Đặt $\overrightarrow{OM} = x$, $\overrightarrow{OA} = a$, $\overrightarrow{OB} = b$. Phương trình viết được là:
$$[x, a]^2 = [x, b][a, b]. \tag{10}$$

Chuyển sang tọa độ theo (3) và (4) ta sẽ được:
$$\eta^2 = \xi. \tag{11}$$

Đường thẳng $OB$ là tiếp tuyến tại $O$. Phương $OA$ là viễn phương của parabol.

## IV. Định nghĩa chung 3 cônic

Trên đây, chúng ta đã định nghĩa riêng mỗi đường cônic và lập phương trình của chúng dưới dạng chính tắc. Bây giờ ta hãy xét quỹ tích sau và định nghĩa nó.

Cho $3$ điểm không thẳng hàng $O, A, B$. Ta sẽ gọi là **cônic** quỹ tích điểm $M$ sao cho (Hình 4):
$$\overline{MOA}^2 + \overline{MOB}^2 = \frac{\mu}{2}\overline{MAB}^2 \quad (\mu \text{ là hằng số}). \tag{12}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-06-conic-chung.svg' | relative_url }}" alt="Hình 4 — Định nghĩa chung 3 đường cônic qua tam giác OAB">
  <figcaption>Hình 4 — Tam giác $OAB$ và điểm $M$ trong định nghĩa chung 3 cônic</figcaption>
</figure>

Cũng với kí hiệu như trên, ta có phương trình sau:
$$[x, a]^2 + [x, b]^2 = \frac{\mu}{2}[x - a, x - b]^2, \quad \mu = \text{const},$$
hay là:
$$2([x, a]^2 + [x, b]^2) - \mu(-[x, b] + [x, a] + [a, b])^2 = 0$$
$$\Rightarrow (2 - \mu)([x, a]^2 + [x, b]^2) + 2\mu[x, a][x, b] - 2\mu[a, b][x, a - b] - \mu[a, b]^2 = 0. \tag{13}$$

Phương trình trên có dạng:
$$\Omega(xx) + 2\Lambda(x) + \alpha = 0, \tag{14}$$
trong đó $\Omega(xx)$ là dạng toàn phương:
$$\Omega(xx) = (2 - \mu)([x, a]^2 + [x, b]^2) + 2\mu[x, a][x, b], \tag{15}$$
còn $\Lambda(x)$ là dạng tuyến tính:
$$\Lambda(x) = -\mu[a, b][x, a - b], \tag{16}$$
và $\alpha$ là hằng số:
$$\alpha = -\mu[a, b]^2. \tag{17}$$

Cùng với các kí hiệu như trong các phần trên, ta sẽ có phương trình sau của cônic theo tọa độ $\xi, \eta$ của $M$:
$$(2 - \mu)(\xi^2 + \eta^2) - 2\mu\xi\eta + 2\mu(\xi + \eta) - \mu = 0. \tag{18}$$

Trong phương trình (18), ta có định thức của dạng toàn phương là:
$$\omega = \begin{vmatrix} 2 - \mu & -\mu \\ -\mu & 2 - \mu \end{vmatrix} = (2 - \mu)^2 - \mu^2 = 4(1 - \mu).$$

Ta suy ra:
1. Nếu $\mu < 1$ thì $\omega > 0$, ta có giống elip.
2. Nếu $\mu > 1$ thì $\omega < 0$, ta có giống hypebol.
3. Nếu $\mu = 1$ thì $\omega = 0$, ta có giống parabol.

**Chú ý.**
1. Căn cứ vào phương trình (18), độc giả có thể tìm tâm của cônic hoặc tìm giá trị của $\mu$ làm cho cônic suy biến.
2. Đặc biệt, độc giả có thể thấy được $3$ điểm $O, A, B$ là liên hợp với nhau từng đôi một đối với đường cônic (tức tam giác $OAB$ là một *tam giác liên hợp*).
