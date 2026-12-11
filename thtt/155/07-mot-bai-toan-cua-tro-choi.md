---
layout: thtt_article
title: "Một bài toán của trò chơi"
slug: "07-mot-bai-toan-cua-tro-choi"
section: "Toán học và đời sống"
author: "Phan Đức Thành"
issue: 155
month: "5–6"
year: 1987
magazine_pages: "15–16"
lang: vi
permalink: /thtt/155/07-mot-bai-toan-cua-tro-choi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/photos/toan-hoc-va-doi-song.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Toán học và đời sống">
</figure>

## 1. Phát biểu bài toán

Giả sử có 2 phe đối lập tham chiến (chẳng hạn 2 người chơi một trò chơi nào đó...). Bên $A$ có lực lượng $a$ (người, tiền, của...) Bên $B$ có lực lượng $b$. Giả sử ở mỗi trận (ván, lần đấu, trận đánh...) khả năng thắng ở bên $A$ là $p$ ($0 < p < 1$), còn khả năng thua là $q$ ($p + q = 1$). Khi thắng bên $A$ được tăng thêm (được thưởng, được bổ sung...) lực lượng của mình $1$ đơn vị, khi thua bên $A$ bị giảm (bị phạt, bị mất...) lực lượng của mình $1$ đơn vị. Sau một số lần đấu có thể xảy ra tình huống: bên $A$ bị mất hết lực lượng $a$ của mình, hoặc bên $A$ thu được toàn bộ lực lượng $a + b$ về phía mình. Tình hình ấy được gọi là *sự thất bại* đối với bên $A$ hoặc thất bại đối với bên $B$. Bài toán đặt ra là hãy xác định khả năng thất bại của bên $A$ là bao nhiêu?

## 2. Mô hình toán học của bài toán

Một chất điểm (hạt) xuất phát từ gốc tọa độ và di động trên một khoảng hữu hạn. Khi đạt đến điểm mút của khoảng thì di động chấm dứt. Chẳng hạn giả sử hạt di động đến các đường thẳng $y = -a$ hay $y = b$ ($a, b > 0$) thì chấm dứt. Di động đã mô tả ở trên tương ứng với di động của hạt xuất phát từ điểm $y = a$ và có biên tại các điểm $y = 0$ và $y = a + b$.

Gọi $Q(a)$ là số đo khả năng hạt xuất phát từ điểm $y = a$ đạt đến đường thẳng $y = 0$ sớm hơn đường thẳng $y = a + b$.

Tương tự gọi $P(a)$ — số đo khả năng hạt đạt đến đường thẳng $y = a + b$ sớm hơn đường thẳng $y = 0$. Người ta chứng minh được rằng $P(a)$ và $Q(a)$ thỏa mãn phương trình:

$$Q(a) = pQ(a + 1) + qQ(a - 1) \tag{1}$$

trong đó $p$ là khả năng hạt từ vị trí $a$ chuyển sang vị trí $a + 1$ ở lần di động đầu tiên và $q$ là khả năng hạt từ vị trí $a$ chuyển sang vị trí $a - 1$.

Rõ ràng là

$$Q(0) = 1, \qquad Q(a + b) = 0. \tag{2}$$

Ta viết lại $(1)$ dưới dạng thuận tiện hơn:

$$q\left(Q(a) - Q(a - 1)\right) = p\left(Q(a + 1) - Q(a)\right). \tag{3}$$

Ta xét 2 trường hợp:

**1)** Giả sử $p = q = 1/2$ (chẳng hạn khi 2 bên ngang sức). Khi ấy với mọi $a$:

$$Q(a) - Q(a - 1) = Q(a + 1) - Q(a) = d.$$

Khi đó $Q(a)$ lập thành cấp số cộng với công sai $d$:

$$Q(a) = Q(0) + ad.$$

Nhờ $(2)$ ta có $d = -\dfrac{1}{a + b}$.

Vậy:

$$Q(a) = 1 - \frac{a}{a + b} = \frac{b}{a + b}. \tag{4}$$

Tương tự từ điều kiện $P(0) = 0$, $P(a + b) = 1$ ta tìm được

$$P(a) = \frac{a}{a + b}.$$

Như vậy ta luôn có $P(a) + Q(a) = 1$.

**2)** Giả sử $p \ne q$. Đặt $h = q/p$, từ $(3)$ ta có

$$Q(a + 1) - Q(a) = h\left(Q(a) - Q(a - 1)\right) = \dots = h^a\left(Q(1) - Q(0)\right).$$

Lấy tổng 2 vế theo $a$ từ $1$ đến $m$ bất kỳ ta có:

$$Q(1) - Q(m + 1) = \left(Q(0) - Q(1)\right)\frac{h(1 - h^m)}{1 - h}. \tag{5}$$

Chú ý đến $(2)$, từ $(5)$ ta có:

$$Q(1) = \frac{h - h^{a+b}}{1 - h^{a+b}}.$$

Cuối cùng ta có:

$$Q(a) = \frac{h^a - h^{a+b}}{1 - h^{a+b}}. \tag{6}$$

Tương tự ta tìm được:

$$P(a) = \frac{1 - h^a}{1 - h^{a+b}}.$$

Như vậy ta lại có: $P(a) + Q(a) = 1$.

Tóm lại khả năng để bên $A$ bị thất bại có số đo bằng

$$Q(a) = \begin{cases} \dfrac{b}{a + b} & \text{nếu } p = q = 1/2, \\[8pt] \dfrac{h^a - h^{a+b}}{1 - h^{a+b}} & \text{nếu } p \ne q. \end{cases}$$

Bảng sau đây cho ta một số giá trị cụ thể của $Q(a)$:

| $p$ | $q$ | $a$ | $b$ | $Q(a)$ |
| :---: | :---: | :---: | :---: | :---: |
| $0{,}5$ | $0{,}5$ | $50$ | $50$ | $0{,}5$ |
| $0{,}5$ | $0{,}5$ | $90$ | $10$ | $0{,}1$ |
| $0{,}45$ | $0{,}55$ | $90$ | $10$ | $0{,}866$ |
| $0{,}6$ | $0{,}4$ | $10$ | $90$ | $0{,}017$ |

Từ bảng trên ta có nhận xét:

- Trong trường hợp $p = q = 1/2$ (hai bên ngang sức) bên nào có lực lượng yếu bên ấy có khả năng thất bại lớn hơn.
- (Suy từ hàng cuối) khi chơi với đối thủ có lực lượng mạnh (giàu) nếu khả năng thắng ở mỗi trận vẫn cao thì khả năng thất bại vẫn bé.

Cuối cùng ta xét trường hợp giới hạn khi bên $A$ chơi với đối thủ «giàu vô hạn» ($b = \infty$) và giả sử khi ấy ta vẫn có $p > q$ (bên $A$ chơi có nghệ thuật hơn).

Bằng cách qua giới hạn khi $b \to \infty$ trong $Q(a)$ và chú ý rằng $h = q/p < 1$ ta đi đến $Q(a) \to h^a$ và khả năng thắng của bên $A$ dần đến giới hạn $1 - h^a$.

Như vậy bên $A$ có lực lượng $a$ vẫn có khả năng thắng không ít lắm mặc dầu đối thủ của nó giàu vô hạn.

Trong toán học có những bài toán khá nổi tiếng hoặc vì nó khám phá được một quy luật khách quan nào đó khá sâu sắc, hoặc vì nó giải quyết được nhiều vấn đề của thực tiễn khá phong phú. Bài toán về «sự thất bại» trên đây là một trong những bài toán thuộc loại đó.
