---
layout: thtt_article
title: "Giải các bài toán thi chọn học sinh giỏi lớp 10 toàn miền Bắc lần thứ X (1970–1971)"
slug: "02-giai-cac-bai-toan-thi-chon-hsg-lop-10-toan-mien-bac-lan-thu-10-1970-1971"
section: "Tiến tới kỳ thi chọn học sinh giỏi toán toàn miền Bắc lần thứ 11"
author: "Lê Văn Thiêm"
issue: 64
month: "1–2"
year: 1972
magazine_pages: "3–6"
lang: vi
permalink: /thtt/64/02-giai-cac-bai-toan-thi-chon-hsg-lop-10-toan-mien-bac-lan-thu-10-1970-1971/
---

## I. Đề bài hình học (3g)

Cho một hình lập phương $ABCDEFGH$ có cạnh $AB = 2a$ và xét các đường thẳng $d$ cắt ba đường thẳng vô hạn $AE, BC$ và $DF$ *(trường hợp đặc biệt $d$ có thể song song với một trong ba đường thẳng đó)*. Gọi $M$ là giao điểm của $d$ với đường thẳng $BC$ và $m$ là khoảng cách từ $M$ đến $B$: $\overline{BM} = m$.

1. Chứng minh rằng mặt phẳng $(MAE)$ cắt $FG$ tại một điểm $E'$ cách $F$ một khoảng $m$ và mặt phẳng $(MDF)$ cắt $EH$ tại một điểm $F'$ cách $H$ một khoảng cũng bằng $m$. Từ đó suy ra cách dựng giao điểm $P$ của đường thẳng $d$ với mặt $(EFGH)$.
2. Tính các khoảng cách từ $P$ đến các đường thẳng $EF$ và $EH$ theo $m$. Tìm một hệ thức giữa hai khoảng cách ấy không phụ thuộc vào $m$. Từ đó suy ra quỹ tích của điểm $P$. Phần nào của quỹ tích thì ứng với các điểm $M$ trên cạnh $BC$?
3. Các đường thẳng $d$ tạo nên một mặt $S$. Mặt $S$ cắt các mặt của hình lập phương theo những đường nào, tại sao?

### Lời giải bài hình học

**1.** Ta dùng định lý: một mặt phẳng cắt hai mặt phẳng song song theo hai đường song song. Vậy mặt phẳng $(MAE)$ cắt mặt $(BCGF)$ theo đường $ME'$ song song với $AE$, tức cũng là song song với $BF$, cho nên $FE' = BM = m$. Cũng vậy mặt phẳng $(MDF)$ cắt mặt $(ADHE)$ theo đường $DF'$ song song với $MF$, cho nên $F'H = m$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-01-hsg-hinh1.svg' | relative_url }}" alt="Hình 1: Hình lập phương ABCDEFGH với các điểm E', F', M">
  <figcaption>Hình 1 — Xác định giao tuyến trên các mặt hình lập phương.</figcaption>
</figure>

Trong hình vuông $EFGH$ ta lấy $FE' = F'H = m$, các đường thẳng $EE', FF'$ cắt nhau tại điểm $P$ phải tìm.

Chú ý rằng nếu $M$ nằm trên đoạn $BC$ thì $E'$ nằm trên đoạn $FG$ và $F'$ nằm trên đoạn $EH$, do đó $P$ nằm trong hình vuông $EFGH$. Còn nếu $M$ nằm ngoài đoạn $BC$, thì $P$ sẽ nằm ngoài hình vuông ấy (xem Hình 2, 3, 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-02-hsg-hinh2.svg' | relative_url }}" alt="Hình 2: Điểm P nằm trong hình vuông EFGH khi 0 < m < 2a">
  <figcaption>Hình 2 — Trường hợp $0 < m < 2a$.</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-03-hsg-hinh3.svg' | relative_url }}" alt="Hình 3: Điểm P nằm ngoài hình vuông EFGH khi m < 0">
  <figcaption>Hình 3 — Trường hợp $m < 0$.</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-04-hsg-hinh4.svg' | relative_url }}" alt="Hình 4: Điểm P nằm ngoài hình vuông EFGH khi m > 2a">
  <figcaption>Hình 4 — Trường hợp $m > 2a$.</figcaption>
</figure>

**2.** Gọi $x$ là khoảng cách từ $P$ đến $HE$ và $y$ là khoảng cách từ $P$ đến $EF$. Nối $HE' \parallel FF'$, thì ta thấy rằng tam giác $EE'H$ có tính chất là đáy $HE$ bằng đường cao tương ứng, vậy tam giác $EPF'$ đồng dạng với nó cũng có tính chất ấy, nghĩa là:

$$x = PP'' = EF' = 2a - m. \tag{1}$$

Mặt khác hai tam giác đồng dạng $EPP'$ và $EE'F$ cho ta:

$$\frac{x}{2a} = \frac{y}{m}, \quad \text{tức là} \quad y = \frac{mx}{2a} = \frac{m(2a - m)}{2a}. \tag{2}$$

Thay $m$ bằng $2a - x$ trong biểu thức của $y$, ta có:

$$y = \frac{(2a - x)x}{2a} \quad \text{hay} \quad y = -\frac{1}{2a}x^2 + x. \tag{3}$$

Ta thấy rằng các lý luận và biểu thức $(1), (2), (3)$ vẫn đúng khi $m < 0$ hay $m > 2a$, tức là khi $M$ nằm ngoài đoạn $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-05-hsg-hinh5.svg' | relative_url }}" alt="Hình 5: Quỹ tích điểm P là parabol đi qua E, F với đỉnh P0(a, a/2)">
  <figcaption>Hình 5 — Quỹ tích điểm $P$ là đường parabol đỉnh $P_0(a, a/2)$.</figcaption>
</figure>

Phương trình $(3)$ là phương trình của một pa-ra-bôn, lõm về phía dưới, đi qua các điểm $E(x = 0, y = 0)$ và $F(x = 2a, y = 0)$, có đỉnh tại điểm $P_0(x = a, y = a/2)$.

Vì, theo các biểu thức $(1)$ và $(2)$, $x$ và $y$ có thể lấy được mọi giá trị tương ứng khi $m$ chạy từ $-\infty$ đến $+\infty$ nên quỹ tích của điểm $P$ là cả đường pa-ra-bôn ấy.

Khi $M$ nằm trên đoạn $BC$ thì $0 < m < 2a$, nên theo $(1), (2)$ thì $x$ và $y$ là dương, và ngược lại $y$ chỉ là dương khi $0 < m < 2a$, cho nên phần của quỹ tích ứng với các điểm $M$ trên đoạn $BC$ là cung $\overset{\frown}{EP_0F}$ nằm trong hình vuông.

**3.** Theo phần trên thì mặt $S$ cắt mặt $(EFGH)$ theo cung pa-ra-bôn $\overset{\frown}{EP_0F}$ đã tìm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-06-hsg-hinh6.svg' | relative_url }}" alt="Hình 6: Giao tuyến mặt S với các mặt hình lập phương theo khung kín EP0FBCQ0DAE">
  <figcaption>Hình 6 — Khung kín $EP_0FBCQ_0DAE$ trên các mặt hình lập phương.</figcaption>
</figure>

Bây giờ thay việc lấy điểm $M$ trên cạnh $BC$, ta lấy điểm $M$ trên cạnh $EA$, thì ta sẽ thấy rằng quỹ tích các giao điểm $Q$ của các đường $d$ với mặt $(DCGH)$ cũng là một cung pa-ra-bôn $\overset{\frown}{DQ_0C}$, bằng cung $\overset{\frown}{EP_0F}$, và mặt $S$ cắt mặt $(DCGH)$ theo cung pa-ra-bôn $\overset{\frown}{DQ_0C}$ ấy.

Rõ ràng là mặt $S$ chứa các cạnh $AE$ và $BC$, vì mỗi điểm $M$ của các cạnh ấy đều thuộc vào một đường $d$, tức là thuộc vào $S$.

Đường $BF$ là một đường $d$ vì nó cắt $BC, DF$ và song song với $AE$, vậy $BF$ cũng nằm trên $S$. Giống như vậy đường $AD$ cũng nằm trên $S$.

Như vậy mặt $S$ cắt các mặt của hình lập phương theo khung kín $EP_0FBCQ_0DAE$ (Hình 6).

Ta hãy chứng minh rằng ngoài khung ấy ra, $S$ không còn cắt các mặt của hình lập phương theo đường nào khác nữa.

Đối với hai mặt $(EFGH)$ và $(DCGH)$ thì ta đã tìm hết quỹ tích của các giao điểm $P$ và $Q$ của các mặt ấy với các đường $d$, như đã làm. Không còn giao điểm nào khác.

Các mặt khác thì đều có chứa hoặc $BC$ hoặc $AE$. Ta lấy $(BCGF)$ chẳng hạn, chứa đường $BC$. Nếu nó lại chứa một điểm $P$ khác của $S$ thì đường $d$ đi qua $P$ vì phải gặp $BC$ nên cũng nằm hoàn toàn trong mặt $(BCGF)$ ấy, vậy nó phải là đường $BF$. Quả vậy, không thể có hai đường $d$ khác nhau trong một mặt phẳng, vì nếu có thì mặt phẳng ấy sẽ chứa ít nhất là hai trong ba đường tựa $AE, BC$ và $DF$, đó là điều vô lý. Vậy mặt $S$ chỉ cắt mặt $(BCGF)$ theo hai đường $BC$ và $BF$ thôi. Ta cũng lý luận như vậy đối với các mặt khác.

**Chú thích.** Chắc các em cũng đã chú ý rằng mặt $S$ trong bài, được tạo ra bởi những đường thẳng $d$, có chứa những đường pa-ra-bôn. Nếu ta tìm giao tuyến của $S$ với các mặt phẳng song song với $(EFGH)$ hay $(DCGH)$ thì cũng được những đường pa-ra-bôn (suy biến thành hai đường thẳng song song khi nó là các mặt $(ABFE)$ hay $(ABCD)$). Nhưng nếu ta tìm giao tuyến của $S$ với các mặt phẳng song song với mặt $(BCGF)$ thì sẽ được những đường hy-pe-bôn (suy biến thành hai đường thẳng vuông góc đối với các mặt $(BCGF)$ và $(ADHE)$). Ta nói mặt $S$ là một mặt *pa-ra-bô-lô-ít hy-pe-bô-líc*, được sử dụng trong một số công trình kiến trúc.

## II. Đề bài đại số (3g)

Người ta xét các cặp phân số tối giản $\frac{m}{n}$ và $\frac{p}{q}$, với $m, n, p, q$ nguyên dương, sao cho nếu $\frac{m}{n} = \tan\alpha$, $\frac{p}{q} = \tan\beta$ thì $\alpha + \beta = 45^\circ$.

1. Cho $m$ và $n$ tìm $p$ và $q$. Khi nào thì có lời giải?
2. Cho $n$ và $q$ tìm $m$ và $p$. Khi nào thì có lời giải?
3. Cho $m$ và $q$ tìm $n$ và $p$. Khi nào thì có một lời giải, khi nào có hai lời giải?

### Lời giải bài đại số

**1.** Ta có $\tan(\alpha + \beta) = 1$ hay $\frac{\tan\alpha + \tan\beta}{1 - \tan\alpha\tan\beta} = 1$, và rút ra:

$$\tan\beta = \frac{1 - \tan\alpha}{1 + \tan\alpha} \quad \text{hay} \quad \frac{p}{q} = \frac{1 - m/n}{1 + m/n} = \frac{n - m}{n + m}.$$

Ta phân biệt ra hai trường hợp:

- **a)** Trong hai số $m$ và $n$ có một số chẵn. Thế thì số kia phải là lẻ. Do đó $n - m$ và $n + m$ đều là lẻ. Nếu chúng có một ước chung thì ước ấy phải là lẻ, nhưng nếu chia hết $n + m$ và $n - m$ thì nó cũng sẽ chia hết $(n + m) + (n - m) = 2n$ và $(n + m) - (n - m) = 2m$, tức là chia hết $n$ và $m$ nguyên tố với nhau. Vậy ước chung ấy phải là $1$, nghĩa là $n + m$ và $n - m$ cũng là nguyên tố với nhau: phân số $\frac{n - m}{n + m}$ là tối giản. Do đó ta có:

$$p = n - m, \qquad q = n + m.$$

Muốn cho $p$ là dương thì phải có điều kiện $n > m$.

- **b)** Cả hai số $m$ và $n$ đều là lẻ. Thế thì $n + m$ và $n - m$ đều là chẵn. Ước chung lớn nhất của chúng cũng là ước chung lớn nhất của $2n$ và $2m$, tức là $2$ vì $n$ và $m$ là nguyên tố với nhau. Vậy hai số $\frac{n - m}{2}$ và $\frac{n + m}{2}$ là nguyên tố với nhau. Do đó từ $\frac{p}{q} = \frac{(n - m)/2}{(n + m)/2}$ ta rút ra:

$$p = \frac{n - m}{2}, \qquad q = \frac{n + m}{2},$$

và phải có $n > m$.

**Tổng kết lại:** Nếu $n > m$, bao giờ cũng có một lời giải duy nhất:

- Nếu $n - m$ lẻ thì

$$p = n - m, \qquad q = n + m. \tag{1}$$

- Nếu $n - m$ chẵn thì

$$p = \frac{n - m}{2}, \qquad q = \frac{n + m}{2}. \tag{2}$$

**2.** Giả sử cho $n$ và $q$, ta hãy tìm $m$ và $p$.

- **a)** Ta hãy tìm nghiệm sao cho $n - m$ là lẻ, tức là có các hệ thức $(1)$. Từ $(1)$ ta rút ra:

$$m = q - n, \qquad p = 2n - q. \tag{3}$$

Vì $m > 0, p > 0$, nên ta phải có $n < q < 2n$. Vì $p = 2n - q$ và $q$ phải là nguyên tố với nhau nên $q$ phải là lẻ và nguyên tố với $n$. Lúc ấy thì theo đẳng thức $(1)$, điều kiện $m$ và $n$ nguyên tố với nhau cũng được đảm bảo. Vậy muốn có nghiệm theo $(3)$ thì ta phải có điều kiện:

$$n < q < 2n, \quad q \text{ lẻ và nguyên tố với } n.$$

- **b)** Ta hãy tìm nghiệm sao cho $n - m$ là chẵn, tức là có các hệ thức $(2)$. Từ $(2)$ ta rút ra:

$$m = 2q - n, \qquad p = n - q. \tag{4}$$

Vì $m > 0, p > 0$, nên ta phải có $q < n < 2q$. Vì $m = 2q - n$ và $n$ phải là nguyên tố với nhau, nên $n$ phải là lẻ và nguyên tố với $q$. Lúc ấy thì theo đẳng thức $(2)$ điều kiện $p$ và $q$ nguyên tố với nhau cũng được đảm bảo. Vậy muốn có nghiệm theo $(4)$ thì ta phải có điều kiện:

$$q < n < 2q, \quad n \text{ lẻ và nguyên tố với } q.$$

**Tổng kết lại:** Ta có một và chỉ một nghiệm duy nhất nếu $n$ và $q$ là nguyên tố với nhau, số lớn hơn phải là lẻ và bé hơn hai lần số kia. Khi ấy nếu $n < q$ thì $m = q - n,\ p = 2n - q$; nếu $n > q$ thì $m = 2q - n,\ p = n - q$.

**3.** Cho $m$ và $q$, tìm $n$ và $p$.

- **a)** Ta hãy tìm nghiệm sao cho $n - m$ là lẻ, tức là có các hệ thức $(1)$. Từ $(1)$ ta rút ra:

$$n = q - m, \qquad p = q - 2m. \tag{5}$$

Vì $n, p$ dương nên phải có $q > 2m$. Vì $p = q - 2m$ và $q$ phải là nguyên tố với nhau, nên $q$ phải là lẻ và nguyên tố với $m$. Lúc ấy điều kiện $n, m$ nguyên tố với nhau cũng được thỏa mãn. Vậy muốn có nghiệm theo $(5)$ thì ta phải có điều kiện:

$$q > 2m, \quad q \text{ lẻ và nguyên tố với } m.$$

- **b)** Ta hãy tìm nghiệm sao cho $n - m$ là chẵn, tức là có các hệ thức $(2)$. Từ $(2)$ ta rút ra:

$$n = 2q - m, \qquad p = q - m. \tag{6}$$

Vì $n, p$ dương nên phải có $q > m$. Vì $n = 2q - m$ và $m$ phải là nguyên tố với nhau nên $m$ phải là lẻ và nguyên tố với $q$. Lúc ấy điều kiện $p$ và $q$ nguyên tố với nhau cũng được đảm bảo. Vậy muốn có nghiệm theo $(6)$ thì ta phải có điều kiện:

$$m < q, \quad m \text{ lẻ và nguyên tố với } q.$$

**Tổng kết lại:** Ta có lời giải nếu các điều kiện sau đây được thỏa mãn: $m$ và $q$ phải là nguyên tố với nhau, $q > m$ và nếu $q < 2m$ thì $m$ phải là lẻ. Nếu các điều kiện ấy được thỏa mãn thì ta có mấy trường hợp:

- **A)** $m < q < 2m$, $m$ lẻ: ta chỉ có **một lời giải**:

$$n = 2q - m, \qquad p = q - m.$$

- **B)** $2m < q$, $m$ chẵn, $q$ lẻ: ta chỉ có **một lời giải**:

$$n = q - m, \qquad p = q - 2m.$$

- **C)** $2m < q$, $m$ lẻ, $q$ chẵn: ta chỉ có **một lời giải**:

$$n = 2q - m, \qquad p = q - m.$$

- **D)** $2m < q$, $m$ lẻ, $q$ lẻ: ta có **hai lời giải**:
  1. $n = q - m, \quad p = q - 2m$;
  2. $n = 2q - m, \quad p = q - m$.

Ngoài bốn trường hợp ấy thì không có lời giải.

*LÊ VĂN THIÊM*
