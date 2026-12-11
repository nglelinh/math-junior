---
layout: thtt_article
title: "Tình huống thay đổi – cách giải thay đổi"
slug: "01-tinh-huong-thay-doi-cach-giai-thay-doi"
section: "Dành cho các bạn Trung học cơ sở"
author: "Vũ Hữu Bình (GV trường THCS Trưng Vương - Hà Nội)"
issue: 257
month: "11"
year: 1998
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/257/01-tinh-huong-thay-doi-cach-giai-thay-doi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

*Các bài toán sau đây đều có chung một nội dung, chúng chỉ khác nhau về con số. Nhưng chính sự khác nhau của con số lại đòi hỏi những cách giải quyết khác nhau.*

## Bài toán 1

*Bên trong đường tròn bán kính $5$ cho $7$ điểm. Chứng minh rằng tồn tại hai điểm có khoảng cách nhỏ hơn $5$.*

**Giải.** Chia hình tròn tâm $O$ ra $6$ hình quạt bằng nhau. Theo nguyên lí Đirichlê, tồn tại hai điểm đã cho thuộc cùng một hình quạt, giả sử $A$ và $B$ thuộc hình quạt $COD$ (h.1) ($A, B$ không thuộc cung của hình quạt).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-01-hinh1.svg' | relative_url }}" alt="Hình 1: Hình quạt COD góc 60 độ chứa hai điểm A, B">
  <figcaption>Hình 1</figcaption>
</figure>

Nếu một trong hai điểm $A, B$ trùng $O$ thì bài toán được chứng minh. Giả sử hai điểm $A$ và $B$ không trùng $O$. Trên $OC$ lấy $A'$ sao cho $OA' = OA$, trên $OD$ lấy $B'$ sao cho $OB' = OB$, thế thì $AB \le A'B'$ (hai tam giác có hai cặp cạnh tương ứng bằng nhau). $\triangle OA'B'$ có $\widehat{O} = 60^\circ$ nên một trong hai góc $\widehat{A'}, \widehat{B'}$ không nhỏ hơn $60^\circ$, chẳng hạn $\widehat{A'} \ge 60^\circ$, thế thì $\widehat{A'OB'} \le \widehat{A'}$. Suy ra $A'B' \le OB' < OD = 5$. Như vậy $AB < 5$.

## Bài toán 2

*Bên trong đường tròn bán kính $5$ cho $6$ điểm. Chứng minh rằng tồn tại hai điểm có khoảng cách nhỏ hơn $5$.*

**Nhận xét.** Nếu giải theo cách ở bài toán 1, chia hình tròn thành $5$ hình quạt bằng nhau để tồn tại một hình quạt chứa hai điểm thì chưa giải được bài toán vì trong hình quạt có cung $360^\circ : 5 = 72^\circ$, tồn tại hai điểm có khoảng cách lớn hơn bán kính, tức là lớn hơn $5$. Ta giải bài toán 2 bằng cách xét các trường hợp để chọn được khoảng cách nhỏ nhất.

**Giải.** Xét hai trường hợp:

- Trường hợp trong $6$ điểm đã cho, tồn tại một điểm là tâm đường tròn. Khi đó bất kì điểm nào trong $5$ điểm còn lại cũng cách tâm một khoảng nhỏ hơn $5$, bài toán được chứng minh.
- Trường hợp trong $6$ điểm đã cho, không có điểm nào là tâm đường tròn. Nếu có hai điểm thuộc cùng một bán kính thì khoảng cách giữa hai điểm đó nhỏ hơn $5$, bài toán được chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-01-hinh2.svg' | relative_url }}" alt="Hình 2: Hình quạt COD với góc O nhỏ hơn hoặc bằng 60 độ">
  <figcaption>Hình 2</figcaption>
</figure>

Nếu không có hai điểm nào thuộc cùng một bán kính, ta vẽ các bán kính qua mỗi điểm đã cho. Có $6$ bán kính, tồn tại hai bán kính tạo với nhau một góc không quá $60^\circ$, giả sử đó là các bán kính $OC, OD$ theo thứ tự đi qua hai điểm đã cho $A, B$ (h.2). $\triangle OAB$ có $\widehat{O} \le 60^\circ$ nên một trong hai góc $\widehat{A}, \widehat{B}$ không nhỏ hơn $60^\circ$, chẳng hạn $\widehat{A} \ge 60^\circ$, thế thì $\widehat{O} \le \widehat{A}$ do đó $AB \le OB < OD = 5$. Như vậy $AB < 5$.

## Bài toán 3

*Bên trong đường tròn bán kính $5$ cho $13$ điểm. Chứng minh rằng tồn tại hai điểm có khoảng cách nhỏ hơn $4$.*

**Nhận xét.** Các cách chia hình tròn thành $12$ hình quạt bằng nhau (như cách giải bài toán 1) hoặc chia hình tròn bởi các bán kính đi qua $13$ điểm đã cho (như cách giải bài toán 2) không giúp ta giải được bài toán 3. Ta giải bài toán 3 bằng phương pháp phản chứng.

**Giải.** Giả sử bất kì hai điểm nào trong $13$ điểm đã cho cũng có khoảng cách lớn hơn hay bằng $4$. Ta sẽ chỉ ra điều mâu thuẫn.

Vì khoảng cách giữa hai điểm đã cho nào cũng lớn hơn hay bằng $4$ nên nếu vẽ $13$ đường tròn bán kính $2$ có tâm là $13$ điểm đã cho thì chúng nằm ngoài nhau hoặc tiếp xúc ngoài và đều nằm trong hình tròn tâm $O$ bán kính $5 + 2 = 7$ (h.3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-01-hinh3.svg' | relative_url }}" alt="Hình 3: Các đường tròn bán kính 2 nằm trong hình tròn bán kính 7">
  <figcaption>Hình 3</figcaption>
</figure>

Do đó:
$$13 \cdot \pi \cdot 2^2 < \pi \cdot 7^2 \implies 52\pi < 49\pi, \text{ vô lí.}$$

Vậy phải tồn tại hai điểm có khoảng cách nhỏ hơn $4$.

## Bài toán 4

*Bên trong đường tròn bán kính $5$ cho $10$ điểm. Chứng minh rằng tồn tại hai điểm có khoảng cách nhỏ hơn $4$.*

**Nhận xét.** Cách giải ở bài toán 3 không áp dụng được cho bài toán 4 vì quan hệ $10 \cdot \pi \cdot 2^2 < \pi \cdot 7^2$ không dẫn đến điều vô lí. Ta thử chia hình tròn $O$ thành $9$ phần bằng nhau (như cách giải ở bài toán 1), tồn tại một phần chứa hai điểm. Nhưng cách chia hình tròn thành $9$ hình quạt bằng nhau không giải được bài toán 4 vì mỗi hình quạt (h.4) "dài quá" (bán kính bằng $5$, tồn tại hai điểm của hình quạt có khoảng cách lớn hơn $4$) và "hẹp quá" (cung hình quạt bằng $360^\circ : 9 = 40^\circ$, không cần thiết phải hẹp đến thế). Ta cải tiến cách giải này bằng cách làm cho các hình quạt "ngắn lại và rộng ra".

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-01-hinh4.svg' | relative_url }}" alt="Hình 4: Hình quạt góc 40 độ bán kính 5">
  <figcaption>Hình 4</figcaption>
</figure>

**Giải.** Chia hình tròn tâm $O$ bán kính $5$ thành hình tròn đồng tâm $O$ bán kính $2$ và hình vành khăn. Lại chia hình vành khăn làm $8$ phần bằng nhau bởi các bán kính kể từ $O$ và tạo thành các góc $45^\circ$ (h.5). Như vậy hình tròn $O$ được chia thành $9$ phần. Theo nguyên lí Đirichlê, tồn tại hai điểm thuộc cùng một phần, chẳng hạn hai điểm $A$ và $B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-01-hinh5.svg' | relative_url }}" alt="Hình 5: Chia hình tròn thành hình tròn bán kính 2 và 8 mảnh hình vành khăn">
  <figcaption>Hình 5</figcaption>
</figure>

Nếu $A, B$ nằm bên trong đường tròn tâm $O$ bán kính $2$ thì $AB < 4$, bài toán được chứng minh.

Nếu $A, B$ thuộc một mảnh của hình vành khăn (có thể ở biên của mảnh hình vành khăn), ta sẽ chứng minh $AB < 4$ bằng cách chứng minh khoảng cách lớn nhất giữa hai điểm thuộc mảnh hình vành khăn nhỏ hơn $4$. Khoảng cách lớn nhất đó là $\max\{FD = CE,\; CD\}$ (để chứng tỏ $AB > AC$ trong đó $BC$ là một dây cung, ta gọi $E$ là giao điểm của trung trực $BC$ với $AB$ thì $AB = AE + EB = AE + EC > AC$) (h.6).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-01-hinh6.svg' | relative_url }}" alt="Hình 6: Tính khoảng cách lớn nhất trong một mảnh hình vành khăn góc 45 độ">
  <figcaption>Hình 6</figcaption>
</figure>

Để tính $FD$, có thể dùng hệ thức lượng trong $\triangle FOD$:
$$FD^2 = OF^2 + OD^2 - 2 \cdot OF \cdot OD \cdot \cos 45^\circ = 4 + 25 - 2 \cdot 2 \cdot 5 \cdot \frac{\sqrt{2}}{2} = 29 - 10\sqrt{2} < 29 - 14 = 15 < 16,$$
suy ra $FD < 4$.

Nếu chưa học đến hệ thức lượng trong tam giác, tính $FD$ như sau:
- $\triangle OHF$ vuông cân $\implies FH = OH = \dfrac{OF}{\sqrt{2}} = \dfrac{2}{\sqrt{2}} = \sqrt{2}$.
- $HD^2 = (5 - \sqrt{2})^2 = 27 - 10\sqrt{2}$.
- $FD^2 = FH^2 + HD^2 = 2 + 27 - 10\sqrt{2} = 29 - 10\sqrt{2} < 29 - 14 = 15 < 16$, suy ra $FD < 4$.

Bạn đọc tự tính tiếp $CD < 4$.

Vậy tồn tại hai điểm đã cho có khoảng cách nhỏ hơn $4$.

**Nhận xét.** Cùng một nội dung, chỉ khác nhau về con số, bốn bài toán trên có bốn cách giải khác nhau. Thế mới biết trong giải toán không thể rập khuôn máy móc. Mỗi tình huống cụ thể đòi hỏi một cách giải quyết thích hợp.

---

Các bạn hãy tìm cách giải quyết thích hợp đối với từng bài trong hai chùm bài tập dưới đây.

### Chùm bài tập thứ nhất

1. Bên trong đường tròn bán kính $6$ cho $5$ điểm. Chứng minh rằng tồn tại hai điểm có khoảng cách nhỏ hơn $9$.
2. Bên trong đường tròn bán kính $6$ cho $4$ điểm. Chứng minh rằng tồn tại hai điểm có khoảng cách nhỏ hơn $9$.
3. Bên trong đường tròn bán kính $6$ cho $17$ điểm. Chứng minh rằng tồn tại hai điểm có khoảng cách nhỏ hơn $4$.

### Chùm bài tập thứ hai

1. Bên trong hình chữ nhật kích thước $3 \times 4$ cho $7$ điểm. Chứng minh rằng tồn tại hai điểm có khoảng cách nhỏ hơn $2{,}24$.
2. Bên trong hình chữ nhật kích thước $3 \times 4$ cho $6$ điểm. Chứng minh rằng tồn tại hai điểm có khoảng cách nhỏ hơn $2{,}24$.
3. Bên trong hình chữ nhật kích thước $3 \times 4$ cho $5$ điểm. Chứng minh rằng tồn tại hai điểm có khoảng cách không quá $2{,}5$.
4. (*). Bên trong hình chữ nhật kích thước $3 \times 4$ cho $4$ điểm. Chứng minh rằng tồn tại hai điểm có khoảng cách không quá $3\dfrac{1}{8}$.

*Hướng dẫn.* Chia hình chữ nhật ra bốn phần bởi một đường chéo và đường trung trực của đường chéo đó.
