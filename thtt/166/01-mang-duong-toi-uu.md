---
layout: thtt_article
title: "Mạng đường tối ưu"
slug: "01-mang-duong-toi-uu"
section: "Toán học và đời sống"
author: "Vũ Đình Hòa"
issue: 166
month: "5–6"
year: 1989
magazine_pages: "1–4"
lang: vi
permalink: /thtt/166/01-mang-duong-toi-uu/
---

### 1. Mở đầu

Từ cổ xưa toán học đã cho người ta biết rằng con đường ngắn nhất nối $2$ điểm trên mặt phẳng là đoạn thẳng nối chúng. Mọi con đường khác nối $2$ điểm này đều có độ dài lớn hơn. Nếu như chúng ta muốn tổng quát hóa tìm con đường có độ dài nhỏ nhất nối ba, bốn hoặc nhiều điểm hơn trên mặt phẳng thì vấn đề nhanh chóng trở nên phức tạp. Tuy nhiên, những vấn đề trên lại hay xuất hiện khi chúng ta phải xây dựng những mạng lưới đường liên tỉnh, hoặc phải kiến thiết một hệ thống kênh phục vụ việc cung cấp nước hoặc các nguồn vật tư cho một số địa điểm nào đó, mà phí tổn bỏ ra tỷ lệ với độ dài của kênh đào. Một mạng đường nối nhiều điểm trên mặt phẳng, có tổng độ dài nhỏ nhất được gọi là *mạng đường tối ưu*.

Trong bài này, khi khảo sát những hệ thống đường như vậy, chúng ta luôn giả thiết rằng chúng gồm các đoạn thẳng hợp thành. Một đoạn đường cong trong thực tế có thể đưa vào lý thuyết là một đoạn thẳng có độ dài bằng độ dài của đoạn đường cong ấy.

### 2. Bài toán 3 xã

Nếu có $3$ xã $A, B$ và $C$ thì mạng lưới đường ngắn nhất nối chúng có độ dài là bao nhiêu? Chúng ta có thể thấy ngay rằng phương án xây dựng đường liên xã này có thể nghĩ tới không chỉ là ba khả năng sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Ba phương án (a), (b), (c) nối trực tiếp 3 xã A, B, C">
  <figcaption>Hình 1</figcaption>
</figure>

mà còn có thể là những phương án như trong hình 2:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2: Ba phương án (d), (e), (f) nối 3 xã A, B, C có thêm ngã ba H">
  <figcaption>Hình 2</figcaption>
</figure>

Trong những phương án ở hình 2, chúng ta thấy mạng đường của chúng ta có thêm một điểm $H$ là ngã ba của mạng đường liên xã. Dễ thấy trong (e) nếu chọn $H$ là chân đường cao hạ từ $C$ xuống $AB$ thì phương án trong (e) tốt hơn phương án trong (a) và (c). Với lý do tương tự thì cả ba phương án (a), (b) và (c) rõ ràng chưa phải tối ưu.

Trong ba phương án (d), (e) và (f) thì bài toán cần giải là phải tìm một điểm $H$ trong mặt phẳng tam giác $ABC$ sao cho tổng $HA + HB + HC$ là nhỏ nhất có thể được. Vận dụng bài toán quen thuộc: «*Độ dài của các khoảng cách từ mọi điểm trên mặt phẳng tới $3$ đỉnh của tam giác đều luôn thỏa mãn bất đẳng thức tam giác. Đẳng thức chỉ xảy ra khi điểm được xét nằm trên đường tròn ngoại tiếp tam giác đều đã cho*», thì điểm cần tìm $H$ phải là điểm nhìn ba cạnh của tam giác $ABC$ dưới ba góc bằng nhau, bằng $120^\circ$, nếu như tam giác $ABC$ có ba góc bé hơn $120^\circ$. Trong trường hợp $\widehat{BAC} \ge 120^\circ$, chẳng hạn, thì chính $A$ là điểm cần tìm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3: Dựng điểm H bằng tam giác đều ACD và đường tròn ngoại tiếp">
  <figcaption>Hình 3</figcaption>
</figure>

Thực vậy, nếu $\widehat{A} < 120^\circ$, $\widehat{B} < 120^\circ$ và $\widehat{C} < 120^\circ$ thì $HA + HB + HC \ge BD$ *(bản in gốc ghi nhầm $\le$)*, ở đây $D$ là đỉnh của tam giác đều $ACD$. Đẳng thức chỉ xảy ra khi điểm $H$ là giao của $BD$ với đường tròn ngoại tiếp tam giác $ACD$, tức là tại vị trí nhìn ba cạnh của tam giác $ABC$ dưới cùng một góc bằng $120^\circ$.

**Bài tập 1.** *Cho tam giác $ABC$ có $\widehat{A} \ge 120^\circ$. Chứng minh rằng $AB + AC \le HA + HB + HC$ *(bản in gốc ghi nhầm $\ge$)* với mọi điểm $H$ tùy ý trong mặt phẳng tam giác $ABC$.*

Suy nghĩ thêm một chút ta sẽ tự hỏi rằng tại sao ta không có thể xây dựng thêm một vài ngã ba để được một hệ thống đường tốt hơn? Nhỡ một mạng đường như hình 4 lại ngắn hơn mạng đường liên xã một ngã ba của chúng ta thì sao?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-01-h4.svg' | relative_url }}" alt="Hình 4: Mạng đường cho 3 xã A, B, C với vòng tam giác nhỏ ở giữa">
  <figcaption>Hình 4</figcaption>
</figure>

Để thấy rằng một suy nghĩ như vậy cũng có cơ sở, chúng ta khảo sát bài toán tiếp:

### 3. Bài toán 4 xã

Có $4$ xã $A, B, C, D$ nằm trên $4$ đỉnh của một hình vuông cạnh $10\text{ km}$. Hỏi rằng độ dài của mạng đường liên xã tối ưu bằng bao nhiêu?

Trước hết chúng ta thấy rằng có nhiều phương án xây dựng mạng đường liên xã. Chúng ta xem xét $3$ phương án sau đây:

**a) Đường liên xã không có ngã $k$ ($k \ge 3$).** Khi đó mạng đường của chúng ta gồm các đoạn đường nối trực tiếp từ xã này tới xã khác và không cắt nhau. Có thể kiểm tra trực tiếp để thấy rằng mọi phương án đều cho chúng ta mạng đường có ba đoạn nối trực tiếp. Do đường nối trực tiếp của hai xã lớn hơn hoặc bằng $10\text{ km}$, cho nên độ dài ngắn nhất sẽ là $30\text{ km}$. Một phương án như vậy được cho ở hình 6.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-01-h5.svg' | relative_url }}" alt="Hình 5: Bốn xã A, B, C, D trên bốn đỉnh hình vuông cạnh 10 km">
  <figcaption>Hình 5</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-01-h6.svg' | relative_url }}" alt="Hình 6: Mạng đường không có ngã ba dài 30 km">
  <figcaption>Hình 6</figcaption>
</figure>

**b) Đường liên xã có một ngã $k$ đường.** Ví dụ của một phương án như vậy được trình bày ở hình 7, và $H$ ở đây là điểm nhìn $AB, BD, AD$ dưới góc $120^\circ$. Lẽ dĩ nhiên một phương án khác có một ngã tư đường được trình bày ở hình 8 cho ta nghiệm tối ưu của phương án có duy nhất một ngã tư đường. Bạn đọc có thể nhanh chóng thấy độ dài tối ưu của phương án này là $20\sqrt{2}\text{ km}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-01-h7.svg' | relative_url }}" alt="Hình 7: Mạng đường có một ngã ba H và cạnh BC">
  <figcaption>Hình 7</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-01-h8.svg' | relative_url }}" alt="Hình 8: Mạng đường có một ngã tư H ở tâm hình vuông">
  <figcaption>Hình 8</figcaption>
</figure>

**c) Đường liên xã có hai ngã ba đường.** Theo phương án này mạng đường cần tìm sẽ có dạng như trong hình 9. Dựng hai tam giác đều $ADP$ và $BQC$, ta có thể thấy độ dài tối ưu là $PQ$ và điểm cụ thể của hai ngã ba có thể xác định được là giao của $PQ$ với hai đường tròn ngoại tiếp các tam giác $ADP$ và $BQC$. Lúc này mạng đường tối ưu dài $10 + 10\sqrt{3}\text{ km}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-01-h9.svg' | relative_url }}" alt="Hình 9: Mạng đường tối ưu hai ngã ba nối bốn đỉnh hình vuông">
  <figcaption>Hình 9</figcaption>
</figure>

So sánh ba phương án a), b) và c) ta có nghiệm tối ưu là $10 + 10\sqrt{3}$ và mạng đường cần dựng được xác định như đã mô tả trong c).

**Bài tập 2.** *Hãy chứng minh rằng mạng đường ở hình 7 dài hơn mạng đường ở hình 8.*

Điều bất ngờ đối với chúng ta là ở trong bài toán $4$ xã này, mạng đường tối ưu có nhiều ngã ba hơn là ở bài toán ba xã. Điều đó khiến chúng ta phải xem xét xây dựng lý luận chính xác để loại trừ khả năng chúng ta bỏ qua các phương án tối ưu khác.

### 4. Bài toán tổng quát $n$ xã

Trên mặt phẳng có $n$ xã. Hỏi rằng mạng đường tối ưu liên xã có độ dài bằng bao nhiêu? Chúng ta có thể thấy rằng một mạng đường tối ưu $T$ nối $n$ xã với nhau có tính chất:

1. Từ một đỉnh (một xã, hoặc một ngã $k$ nào đấy) của $T$ ta luôn có thể đi tới mọi đỉnh khác của $T$ ($T$ liên thông).
2. Giữa hai đỉnh bất kỳ của $T$ chỉ có một con đường duy nhất (dọc theo $T$) nối chúng với nhau (Tức là $T$ không có một đường vòng khép kín nào cả).

Một mạng đường như vậy được gọi là *một cây*. Hình ảnh rất gần gũi của cây là mạng đường dây tải điện hoặc mạng đường ống dẫn nước.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-01-h10.svg' | relative_url }}" alt="Hình 10: Cây liên thông nối n xã A1, A2, A3, ..., An">
  <figcaption>Hình 10</figcaption>
</figure>

**Bài tập 3.** *Chứng minh rằng nếu $T$ là một cây có $n \ge 2$ đỉnh thì $T$ có $2$ đỉnh treo, tức là $2$ nhánh cụt, đi vào không thể đi tiếp được.*

Với tính chất vừa được nêu ta có thể thấy ngay, bằng quy nạp, rằng một cây có $k$ đỉnh thì có $k - 1$ cạnh. Gọi số ngã $k$ của $T$ là $t$, khi đó tổng số các cạnh xuất phát từ các đỉnh của $T$ (từ các ngã $k$ có lớn hơn hoặc bằng $3$ cạnh, từ các xã có nhiều hơn hoặc bằng $1$ cạnh) không ít hơn $3t + n$. Do mỗi cạnh được tính đúng hai lần, nên tổng này bằng $2(t + n - 1)$ (do $T$ có $t + n$ đỉnh). Suy ra:

$$2(t + n - 1) \ge 3t + n,$$

hay là:

$$n - 2 \ge t.$$

Đẳng thức chỉ xảy ra khi mọi đỉnh thêm vào chỉ là ngã ba (có đúng ba cạnh xuất phát) và các xã đều là đỉnh treo.

**Bài tập 4.** *Chứng minh rằng với một sai số nhỏ tùy ý, mọi cây đều đưa về dạng cây chỉ có đúng ngã ba và đỉnh treo mà thôi.*

Với kết luận này, ta thấy rằng khi khảo sát chúng ta chỉ cần khảo sát các mô hình tối ưu có đúng $n - 2$ ngã ba và các xã là các đỉnh treo mà thôi. Hai thắc mắc trước của chúng ta được giải quyết. Trong trường hợp tam giác, chỉ có thể có thêm một ngã ba mà thôi; trong trường hợp tứ giác thì mạng đường có $2$ ngã ba...

### 5. Quy tắc góc $120^\circ$

Qua lời giải của bài toán $3$ xã và $4$ xã, ta thấy rằng các đoạn rẽ tuân theo quy luật quay $120^\circ$. Ngoài ra, kết luận này cũng đã được kiểm tra bằng thí nghiệm cơ học đơn giản. Lưu ý rằng nếu gọi một cây liên xã thỏa mãn điều kiện là mỗi khi tới ngã ba ta phải quay $120^\circ$ để đi tiếp, là một cây tối ưu, thì nghiệm thực sự của bài toán mạng đường liên xã là một cây tối ưu. Vì một hệ thống $n$ xã đã cho có thể có nhiều cây tối ưu. Như trường hợp $n = 6$ và các xã được bố trí trên đỉnh của lục giác đều, ta thấy có các cây tối ưu cần khảo sát là:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/166/figures/fig-01-h11.svg' | relative_url }}" alt="Hình 11: Các cây tối ưu a), b), c) cho 6 xã ở đỉnh lục giác đều">
  <figcaption>Hình 11</figcaption>
</figure>

**Bài tập 5.** *Hãy giải bài toán mạng đường liên xã ngắn nhất cho $6$ xã nằm ở $6$ đỉnh của lục giác đều cạnh $10\text{ km}$.*

Người ta đã chứng minh được rằng mọi nghiệm tối ưu cho bài toán mạng đường liên xã ngắn nhất đều thỏa mãn:

1. Mọi ngã $k$ đường đều có đúng $3$ cạnh xuất phát.
2. Mọi xã có ít hơn hoặc $3$ đường xuất phát.

Trong thực tiễn nhiều khi phí tổn xây đường không chỉ phụ thuộc vào độ dài Ơclít của $2$ điểm trên mặt phẳng. Chẳng hạn như khi đi từ một điểm $A$ ở thấp lên điểm $B$ cao hơn bằng cầu thang hoặc thang máy thì khoảng cách được tính theo tổng hai tọa độ của đoạn $AB$. Khi đó phạm vi nghiên cứu đã đi ra khỏi nội dung bài báo này để bước vào một lĩnh vực khác đầy kết quả thú vị.
