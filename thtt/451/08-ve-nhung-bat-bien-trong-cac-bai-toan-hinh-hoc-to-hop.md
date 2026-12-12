---
layout: thtt_article
title: "Về những bất biến trong các bài toán hình học tổ hợp (Tiếp theo kì trước)"
slug: "08-ve-nhung-bat-bien-trong-cac-bai-toan-hinh-hoc-to-hop"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Đỗ Minh Khoa (Warszawa, Ba Lan — Email: khoakarol@gmail.com)"
issue: 451
month: "01"
year: 2015
magazine_pages: "12–15"
pages: "12–15"
lang: vi
permalink: /thtt/451/08-ve-nhung-bat-bien-trong-cac-bai-toan-hinh-hoc-to-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/photos/header-sauthem.webp' | relative_url }}" alt="Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

## PHẦN II: Hình khối

### 3. Những bài toán liên quan đến hình khối

**Bài toán 3.1.** *Một miếng pho mát hình lập phương $3 \times 3 \times 3$ gồm $27$ miếng lập phương nhỏ $1 \times 1 \times 1$. Phải cắt ít nhất bao nhiêu lần bằng dao để chia miếng pho mát đó thành $27$ miếng nhỏ $1 \times 1 \times 1$?*

*Lời giải.* Xét khối lập phương nhỏ ở tâm, có sáu mặt. Từ đây ta suy ra phải cắt ít nhất là $6$ lần, mỗi lát cắt đi qua $6$ mặt của khối lập phương nhỏ đó. Bạn đọc dễ dàng chỉ ra cách cắt $6$ nhát để được $27$ viên như bài toán yêu cầu. $\square$

**Bài toán 3.2.** *Chứng minh rằng hình lập phương không thể chia ra thành hữu hạn các hình lập phương khác nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-08-hinh-6.svg' | relative_url }}" alt="Hình 6 — Cạnh của Ki không thể tiếp xúc với cạnh của K">
  <figcaption>Hình 6. Cạnh của $K_i$ không thể tiếp xúc với cạnh của $K$</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-08-hinh-7.svg' | relative_url }}" alt="Hình 7 — Khối nhỏ nhất nằm phía trong khối K">
  <figcaption>Hình 7. Khối nhỏ nhất nằm phía trong khối $K$</figcaption>
</figure>

*Chứng minh.* Trước hết, ta dễ dàng chứng minh khẳng định sau:

**Khẳng định 3.1.** *Giả sử một hình vuông được ghép bởi các hình vuông nhỏ (kích thước) khác nhau (các cạnh song song). Khi đó, cạnh của hình vuông nhỏ nhất không nằm trên cạnh hình vuông ban đầu. Nói cách khác, hình vuông nhỏ nhất phải nằm hoàn toàn bên trong của hình vuông ban đầu (xem các Hình 6, 7).*

Bây giờ, ta chứng minh Bài toán 3.2 bằng phản chứng. Giả sử hình lập phương $K$ có thể chia ra thành hữu hạn các hình lập phương nhỏ khác nhau. Xét hình vuông đáy của hình lập phương $K$. Hình vuông đáy này được phủ hữu hạn các đáy những khối lập phương nhỏ. Gọi $K_1$ là khối lập phương nhỏ nhất trong số các khối như thế. Từ Khẳng định 3.1 ta suy ra khối lập phương (kích thước) nhỏ nhất $K_1$ phải nằm hoàn toàn phía trong khối $K$, đồng thời độ dài cạnh của nó nhỏ hơn cạnh của bốn khối hộp tiếp xúc với bốn mặt bên của nó. Từ đây ta suy ra, mặt đáy trên của $K_1$ cũng được phủ bởi hữu hạn các hình vuông là đáy của những khối lập phương nhỏ hơn (xem Hình 6). Tiếp tục quá trình trên, tồn tại khối lập phương nhỏ nhất $K_2$. Từ đây ta suy ra tồn tại vô hạn các khối lập phương có kích thước nhỏ dần $K_1, K_2, K_3, \dots$

Quá trình này được tiếp tục vô hạn. Như vậy, ta không thể chọn được khối lập phương (kích thước) nhỏ nhất. Điều này mâu thuẫn với nguyên lí cực hạn của tập hữu hạn: mọi tập hữu hạn đều tồn tại giá trị lớn nhất và nhỏ nhất. $\square$

*Nhận xét 3.3.* Tuy vậy, đối với bài toán hai chiều, kết quả hoàn toàn khác. Thực vậy, hình vuông có thể được ghép bởi hữu hạn các hình vuông nhỏ khác nhau. Chẳng hạn, bạn đọc có thể chỉ ra cách cắt hình vuông thành $21$, hoặc $24$ hình vuông nhỏ.

**Bài toán 3.4.** *Hãy tìm tất cả các giá trị $n \in \mathbb{N}$ sao cho từ một khối $K$ (xem Hình 8) có thể ghép thành hình lập phương $n \times n \times n$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-08-hinh-8.svg' | relative_url }}" alt="Hình 8 — Khối K trong Bài toán 3.4">
  <figcaption>Hình 8. Khối $K$ trong Bài toán 3.4</figcaption>
</figure>

*Lời giải.* Ta thấy khối $K$ gồm $12$ khối đơn vị xếp thành bậc thang $12 = 2 + 4 + 6$. Ta gọi:
1. Đáy I: $1 \times 2 \times 3$.
2. Đáy II: $1 \times 2 \times 2$.
3. Đáy III: $1 \times 1 \times 2$.

Dễ thấy hai khối $K$ ghép lại thành khối hộp chữ nhật $2 \times 3 \times 4$. Như vậy, nếu $n = 12k$ thì có thể ghép $12^2 \cdot k^3$ khối $K$ thành khối hộp chữ nhật $n \times n \times n$.

Ta sẽ chứng minh $n = 12k$ cũng là điều kiện cần. Vì $|K| = 12$ khối đơn vị nên $n^3 \vdots 12$. Ta suy ra $n \vdots 6$. Đặt $n = 6l$ nên số khối $K$ bằng $\dfrac{n^3}{12} = 18l^3$.

Ta tô màu khối $2 \times 2 \times 2$ bằng tám màu khác nhau. Xét thấy khối có tọa độ $(x, y, z)$ cùng màu với khối $(x', y', z')$ khi các số $(x - x'), (y - y'), (z - z')$ cùng chẵn. Nhận thấy trong khối $K$ có sáu khối đơn vị ($1 \times 1 \times 1$) được tô bởi sáu màu, hai màu còn lại được tô cho sáu khối còn lại và mỗi màu tô cho đúng ba khối. Bây giờ, chọn một màu từ tám màu được tô (ví dụ màu đỏ). Gọi $p$ là số khối $K$ mà màu đỏ được tô ba lần. Trong khối lập phương gồm $m = \dfrac{n^3}{12} = 18l^3$ khối $K$ thì màu đỏ xuất hiện $3p + (m - p) = m + 2p$ lần. Mặt khác, trong khối lập phương cạnh $6l = n$ thì màu đỏ xuất hiện $\dfrac{12m}{8}$ lần. Suy ra $m = 4p$. Do đó $m \vdots 4$ hay $l \vdots 2$. Vậy $n \vdots 12$. $\square$

Bạn đọc tự chứng minh bài toán sau đây.

**Bài toán 3.5.** *Cho hình khối $P$ kích thước $2 \times 2 \times 2$ nhưng khuyết một khối đơn vị như Hình 9. Chứng minh rằng khối $T = 2^n \times 2^n \times 2^n$ khuyết một khối đơn vị đều có thể được ghép từ những khối $P$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-08-hinh-9.svg' | relative_url }}" alt="Hình 9 — Khối P trong Bài toán 3.5">
  <figcaption>Hình 9. Khối $P$ trong Bài toán 3.5</figcaption>
</figure>

**Bài toán 3.6.** *Khối lập phương $T = 20 \times 20 \times 20$ được lấp kín bằng các khối $K = 2 \times 2 \times 1$. Chứng minh rằng tồn tại một đường thẳng song song với các cạnh của $T$ xuyên qua khối $T$ mà không cắt vào phần bên trong của các khối $K$.*

*Chứng minh.* Ta chia mỗi mặt bên của khối $T$ thành bàn cờ $20 \times 20$. Đánh dấu màu đỏ tất cả các nút ô vuông bên trong hình vuông $20 \times 20$. Trong mỗi mặt bên, có tất cả $(20 - 1)(20 - 1) = 19^2 = 361$ nút đỏ. Ta thấy có tất cả $3 \times 361 = 1083$ đường thẳng song song với các cạnh của $T$ và đi qua các điểm nút đỏ đó sẽ cắt một số chẵn các khối $K$. Nhắc lại rằng khối $T$ gồm $2000$ khối $K$. Nếu không có đường nào không cắt khối $K$ thì $1083$ đường cắt ít nhất $2 \times 1083 > 2000$ khối. Mâu thuẫn. $\square$

**Bài toán 3.7.** *Khối lập phương $K := 19 \times 19 \times 19$ được ghép bởi các khối hộp $1 \times 1 \times 4$, nhưng khuyết một khối nhỏ (dễ thấy $19 \times 19 \times 19 \equiv 3 \pmod{4}$). Chứng minh rằng khối khuyết đó nằm không ở mặt ngoài của khối lập phương $19 \times 19 \times 19$, nghĩa là khối khuyết đó ở phía trong khối lập phương (không nhìn thấy được).*

*Chứng minh.* Ta đặt khối lập phương $K$ trong hệ tọa độ của không gian ba chiều $Oxyz$, sao cho một trong các đỉnh có trùng với gốc tọa độ và ba mặt (một mặt đáy và hai mặt bên) thuộc mặt phẳng $Oxy, Oyz, Ozx$. Kí hiệu $(x, y, z) \in \mathbb{N} \times \mathbb{N} \times \mathbb{N}$ ($1 \le x, y, z \le 19$) là tọa độ tâm của các khối nhỏ ($1 \times 1 \times 1$) trong khối lập phương $19 \times 19 \times 19$ theo hệ tọa độ nguyên. Ta đánh dấu đỏ cho các khối nhỏ mà tâm của nó có tọa độ là $(x, y, z) = (\text{lẻ}, \text{lẻ}, \text{lẻ})$ (hoặc tương ứng tọa độ chẵn theo chỉ số $0 \dots 18$, ở đây có cả thảy $\left(\dfrac{19 - 1}{2}\right)^3 = 9^3$ khối đỏ).

Mỗi khối đơn vị thuộc sáu mặt bên của khối $K$ đều không được tô đỏ, vì các mặt bên đều có ít nhất một tọa độ chẵn: $(0, y, z); (x, 0, z); (x, y, 0); (18, y, z); (x, 18, z); (x, y, 18)$, ở đây $1 \le x, y, z \le 18$. Mặt khác, mỗi khối hộp $1 \times 1 \times 4$ sẽ chứa đúng hai đỏ hoặc không chứa đỏ nào. Suy ra sẽ có một khối đỏ bị lấp (chính là khối khuyết, vì $9^3$ lẻ). Thực tế khối này không nằm trên bề mặt của khối $19 \times 19 \times 19$. $\square$

## PHẦN III. Bài tập chọn lọc và bài toán mở

### 4. Bài tập

Mục này đưa ra một số bài tập nhằm minh họa cho những phương pháp kiến thiết đã trình bày ở trên. Bạn đọc có thể khám phá và tìm ra những điều thú vị ở đó. Tuy nhiên, tìm ra lời giải cho mỗi bài tập này, nói chung không đơn giản.

- **Bài toán 4.1.** Một bàn cờ hình vuông $2n \times 2n$ gồm $4n^2$ ô đơn vị được tô màu xen kẽ trắng–đen. Ta thực hiện phép đổi màu các ô vuông đơn vị. Khoanh một hình chữ nhật bất kì ($k \times l \in 2n \times 2n$). Đổi màu tất cả các ô trong $k \times l$ (đen đổi thành trắng, trắng đổi thành đen). Tìm số lần thực hiện tối thiểu để bàn cờ $2n \times 2n$ còn lại tất cả các ô cùng màu.
- **Bài toán 4.2.** Bàn cờ $8 \times 8$ được tô màu trắng–đen xen kẽ. Nếu ta bỏ bớt hai ô vuông nhỏ khác màu bất kì thì bàn cờ còn lại $62$ ô. Chứng minh rằng phần còn lại luôn được phủ kín bằng $31$ thanh $1 \times 2$.
- **Bài toán 4.3.** Bàn cờ $8 \times 8$ có được phủ kín bằng $15$ hình chữ L (gồm bốn hình $1 \times 1$) và một hình $2 \times 2$ không?
- **Bài toán 4.4.** Bàn cờ $10 \times 10$ được lát kín bằng $50$ thanh hình chữ nhật $1 \times 2$. Hỏi có cách lát nào để số thanh nằm ngang bằng số thanh nằm dọc và bằng $25$ thanh?
- **Bài toán 4.5.** Một hình chữ nhật được cắt thành $5$ hình chữ nhật nhỏ cùng diện tích. Chứng minh rằng có ít nhất hai hình chữ nhật nhỏ bằng nhau.
- **Bài toán 4.6.** Chứng minh rằng không thể cắt tấm bìa hình vuông thành $5$ hình vuông nhỏ.
- **Bài toán 4.7.** Chứng minh rằng hình vuông không thể chia ra thành một số lẻ các tam giác có cùng diện tích.
- **Nhận xét 4.8.** Tuy thế, hình vuông có thể chia ra thành số chẵn các tam giác có cùng diện tích.
- **Bài toán 4.9.** Bàn cờ $n \times n$ sẽ được chọn ra $(2n - 1)$ ô bất kì. Chứng minh rằng có thể tô màu một số ô trong $(2n - 1)$ ô trên sao cho: với mỗi hàng và với mỗi cột số ô được tô màu đều là chẵn, hoặc với mỗi hàng và với mỗi cột số ô màu đều là lẻ.
- **Bài toán 4.10.** Bàn cờ $n \times n$ được tô màu trắng–đen xen kẽ. Mỗi lần ta thay đổi màu các ô trên một hàng hoặc một cột (đen chuyển thành trắng, trắng chuyển thành đen). Hỏi sẽ có ít nhất bao nhiêu ô trắng có thể còn lại trên bàn cờ?
- **Bài toán 4.11.** Hỏi có thể viết các số từ $1$ đến $n^2$ vào các ô bàn cờ $n^2 \times n^2$ sao cho: mỗi cột, mỗi hàng và mỗi bàn cờ con $n \times n$ đều chứa $n^2$ số của tập $A = \{1, 2, \dots, n^2\}$.
- **Bài toán 4.12.** Bàn cờ hình chữ nhật $m \times n$ ($m, n \ge 5$) được tô màu trắng–đen xen kẽ. Ta thực hiện các bước sau: lấy một thanh $1 \times k$ ($k$ lẻ). Sau đó sẽ đổi màu các ô trong thanh đó bằng màu mà có số ô nhỏ hơn màu kia. Chứng minh rằng bằng hữu hạn các bước như trên, ta có thể thay đổi toàn bộ các ô bàn cờ thành một màu.
- **Bài toán 4.13.** Bàn cờ $90 \times 91$ có thể cắt ra thành các hình chữ nhật $9 \times 10$ không?
- **Bài toán 4.14.** Một khối hộp $a \times b \times c$ được đặt gọn trong khối hộp kích thước $x \times y \times z$. Chứng minh rằng $a + b + c \le x + y + z$.
- **Bài toán 4.15.** Nếu tứ diện $T_1$ đặt gọn trong hình tứ diện $T_2$ thì tổng các cạnh $T_1$ sẽ luôn nhỏ hơn tổng chiều dài các cạnh $T_2$ không?
- **Bài toán 4.16.** Kí hiệu $\delta(T)$ là tổng chiều dài các cạnh của tứ diện $T$. Chứng minh rằng nếu $T_1 \subset T_2$ thì $\delta(T_1) \le \dfrac{4}{3}\delta(T_2)$.

### 5. Một số bài toán mở

Hình học tổ hợp vẫn được xem như là lĩnh vực toán học có nhiều bài toán tưởng chừng như sơ cấp (do có thể hiểu được ngay cả với học sinh phổ thông) nhưng lại rất khó chứng minh. Sau đây là những bài toán như thế:

1. Có thể cắt một tấm bìa hình chữ nhật thành $5, 7$, hoặc $9$ hình giống nhau (đồng dạng) mà chúng không phải hình chữ nhật không?
2. Tồn tại hay không hình vuông cạnh $n \ge 22$ ($n \in \mathbb{N}$) mà không thể cắt ra thành các hình vuông cạnh nguyên sao cho mỗi hình vuông không xuất hiện quá hai lần?
3. Cho số nguyên tố bất kì $p$ và bảng kích thước $p \times p$ trong đó các ô được điền liên tiếp theo hàng và cột các số nguyên dương từ $1$ đến $p^2$ (xem Bảng 1). Phải chăng trong mỗi hàng và trong mỗi cột luôn có ít nhất một ô chứa số nguyên tố?

| 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| 6 | 7 | 8 | 9 | 10 |
| 11 | 12 | 13 | 14 | 15 |
| 16 | 17 | 18 | 19 | 20 |
| 21 | 22 | 23 | 24 | 25 |

*Bảng 1. Đánh số bảng $5 \times 5$*

4. **(Euler – viên gạch hoàn hảo).** Tồn tại hay không hình hộp chữ nhật mà tất cả các cạnh và đường chéo có số đo nguyên? (Hình 10).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-08-hinh-10.svg' | relative_url }}" alt="Hình 10 — Viên gạch Euler">
  <figcaption>Hình 10. Viên gạch Euler</figcaption>
</figure>

Sử dụng siêu máy tính vào năm 2012 người ta chứng minh được rằng viên gạch Euler (nếu tồn tại) thì kích thước phải rất lớn. Cụ thể, độ dài một trong các cạnh phải lớn hơn $3 \cdot 10^{12}$ và độ dài cạnh nhỏ nhất cũng phải lớn hơn $10^{10}$.

Đối với viên gạch hoàn hảo Euler, câu trả lời là khẳng định nếu chỉ đòi hỏi số đo nguyên của ba cạnh và đường chéo các mặt bên. Thực vậy, ba cạnh hình hộp chữ nhật có độ dài $(44, 117, 240)$ là một trong vô số viên gạch như thế:

$$117^2 + 44^2 = 125^2; \qquad 117^2 + 240^2 = 267^2; \qquad 44^2 + 240^2 = 244^2.$$

Có vô số viên gạch như thế này, vì viên gạch có kích thước ba cạnh là $(44k, 117k, 240k)$ có số đo ba đường chéo nguyên.

Hai nhà toán học F.J. Sawyer và C.A. Reiter đã chứng minh được rằng tồn tại khối hộp hình bình hành (xem Hình 11) với số đo các cạnh và đường chéo là những số nguyên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-08-hinh-11.svg' | relative_url }}" alt="Hình 11 — Viên gạch bình hành">
  <figcaption>Hình 11. Viên gạch bình hành</figcaption>
</figure>

Đến thời điểm này, tồn tại hay không viên gạch hoàn hảo Euler vẫn là một bài toán mở. Đây cũng là một thách thức thú vị đối với toán học.
