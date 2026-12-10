---
layout: thtt_article
title: "Về một lớp bài toán hình học"
slug: "06-ve-mot-lop-bai-toan-hinh-hoc"
section: "Bài viết chuyên đề"
author: "Phạm Thu Hà"
issue: 136
month: "3–4"
year: 1984
magazine_pages: "13–14"
lang: vi
permalink: /thtt/136/06-ve-mot-lop-bai-toan-hinh-hoc/
---

Bài báo này giới thiệu với bạn đọc một phương pháp có ích cho việc giải nhiều bài toán hình học thường được coi là không mẫu mực và hay gặp trong các kỳ thi chuyên toán và học sinh giỏi.

Trước tiên chúng ta hãy làm quen với một khái niệm mới: *Lân cận bán kính $r$ của một hình phẳng là tập hợp các điểm trên mặt phẳng có khoảng cách tới hình đã cho không vượt quá $r$*. Ở đây ta hiểu khoảng cách từ một điểm $A$ tới một hình $(H)$ là khoảng cách bé nhất từ điểm $A$ đến một điểm bất kỳ của $(H)$. Ví dụ lân cận bán kính $r$ của một điểm $O$ là hình tròn tâm $O$ bán kính $r$, lân cận bán kính $r$ của một hình tròn bán kính $R$ là hình tròn đồng tâm bán kính $R + r$, còn lân cận bán kính $r$ của một đoạn thẳng là một hình chữ nhật cùng với hai nửa hình tròn bán kính $r$ ở hai đầu, v.v... Bạn đọc hãy tự tìm lấy lân cận bán kính $r$ của một đa giác, một đường gấp khúc.

Phương pháp mà chúng tôi muốn giới thiệu với các bạn dựa trên hai nguyên lý hình học rất đơn giản sau đây mà chứng minh xin nhường cho bạn đọc.

**Nguyên lý 1:** *Cho các hình phẳng $(H_1), (H_2), \dots, (H_n)$ và $(K)$. Nếu tổng diện tích các hình $(H_1), (H_2), \dots, (H_n)$ mà nhỏ hơn diện tích hình $(K)$ thì phải có một điểm của $(K)$ mà nằm ngoài tất cả các hình $(H_i)$ ($i = 1, 2, \dots, n$).*

**Nguyên lý 2:** *Nếu các hình phẳng $(H_1), (H_2), \dots, (H_n)$ nằm trong hình phẳng $(K)$ sao cho tổng diện tích của chúng lớn hơn diện tích $(K)$ thì phải có hai hình $(H_i)$ và $(H_j)$ nào đó ($i, j \in \{1, 2, \dots, n\}$) có điểm chung.*

Bây giờ ta hãy làm quen với phương pháp mới thông qua một vài ví dụ.

---

**Bài toán 1.** *Một tờ giấy hình tròn bán kính $100\text{ cm}$ có $9800$ lỗ kim châm. Chứng minh rằng khi đó có thể cắt ra một hình tròn bán kính $1\text{ cm}$ không có lỗ kim châm nào.*

*Giải.* Để hình tròn phải tìm không chứa lỗ kim châm nào thì tâm của nó phải nằm ngoài tất cả các lân cận bán kính $1\text{ cm}$ của mọi lỗ kim châm. Mặt khác để hình tròn đó nằm trọn trong tờ giấy ban đầu tâm của nó phải nằm trong hình tròn đồng tâm với tờ giấy, bán kính $100 - 1 = 99\text{ (cm)}$.

Mà tổng diện tích của $9800$ lân cận bằng $9800 \cdot \pi \cdot 1^2 = 9800\pi\text{ (cm}^2\text{)}$ nhỏ hơn diện tích của hình tròn bán kính $99\text{ cm}$ ($= 9801\pi\text{ cm}^2$). Do đó theo nguyên lý 1 phải tồn tại điểm $I$ nằm trong hình tròn bán kính $99\text{ cm}$ và nằm ngoài mọi lân cận. Rõ ràng hình tròn tâm $I$ bán kính $1\text{ cm}$ là hình tròn phải tìm.

---

**Bài toán 2** *(Đề dự bị thi vô địch quốc tế).* *Trong một hình vuông cạnh $38\text{ cm}$ có $100$ đa giác lồi, mỗi đa giác có diện tích $\le \pi\text{ cm}^2$ còn chu vi thì $\le 2\pi\text{ cm}$. Chứng minh rằng trong hình vuông tồn tại một hình tròn bán kính $1\text{ cm}$ không cắt đa giác nào.*

*Giải.* Để hình tròn phải tìm không cắt đa giác nào, tâm của nó phải nằm ngoài các lân cận bán kính $1\text{ cm}$ của tất cả các đa giác. Mặt khác để hình tròn bán kính $1\text{ cm}$ nằm trọn trong hình vuông cạnh $38\text{ cm}$ thì tâm của nó phải nằm trong hình vuông cạnh $36\text{ cm}$ (nhận được từ hình vuông đã cho bằng cách tịnh tiến mỗi cạnh về phía trong $1\text{ cm}$). Ta phải chứng minh tồn tại một điểm như vậy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/136/figures/fig-06-h1.svg' | relative_url }}" alt="Hình 1: Lân cận bán kính r của một đa giác lồi gồm đa giác, các hình chữ nhật và các hình quạt">
  <figcaption>Hình 1</figcaption>
</figure>

Diện tích lân cận bán kính $r$ của một đa giác lồi (H.1) bằng:

$$\text{diện tích đa giác} + \text{tổng diện tích các hình chữ nhật} + \text{tổng diện tích các hình quạt}.$$

Để ý rằng góc ở tâm của mỗi hình quạt chính bằng góc ngoài tương ứng của đa giác nên tổng diện tích các hình quạt chính là diện tích hình tròn bán kính $1\text{ cm}$. Do đó theo giả thiết, diện tích mỗi lân cận sẽ bé hơn hoặc bằng

$$\pi + 2\pi \cdot 1 + \pi \cdot 1^2 = 4\pi\text{ (cm}^2\text{)}$$

và tổng diện tích lân cận của $100$ đa giác sẽ bé hơn

$$100 \cdot 4\pi = 400\pi\text{ (cm}^2\text{)} < 100 \cdot 4 \cdot 3{,}2 = 1280 < 1296 = 36^2\text{ (cm}^2\text{)}$$

là diện tích hình vuông. Theo nguyên lý 1 phải có điểm $I$ nằm trong hình vuông cạnh $36\text{ cm}$ và nằm ngoài các lân cận và đó chính là tâm của hình tròn phải tìm.

---

**Bài toán 3.** *Trong hình chữ nhật kích thước $10 \times 20$ có $132$ đoạn thẳng độ dài $1$. Chứng minh rằng bao giờ cũng tìm được $2$ điểm nằm trên $2$ đoạn khác nhau có khoảng cách không vượt quá $1$.*

*Giải.* Xét các lân cận bán kính $1/2$ của mỗi đoạn thẳng (H.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/136/figures/fig-06-h2.svg' | relative_url }}" alt="Hình 2: Lân cận bán kính 1/2 của đoạn thẳng AB">
  <figcaption>Hình 2</figcaption>
</figure>

Dễ dàng tính được diện tích của mỗi lân cận là

$$1 \times 1 + \pi \cdot (1/2)^2 = 1 + \pi/4.$$

Do đó tổng diện tích các lân cận bằng

$$132(1 + \pi/4) > 132(1 + 3/4) = 231.$$

Mà các lân cận này đều nằm trong hình chữ nhật kích thước $11 \times 21$ (nhận được bằng cách tịnh tiến mỗi cạnh của hình chữ nhật đã cho ra phía ngoài $1/2$). Theo nguyên lý 2 phải có $2$ lân cận của hai đoạn thẳng có điểm chung, do đó trên hai đoạn này phải có hai điểm mà khoảng cách tới điểm chung đều không vượt quá $1/2$, đó chính là hai điểm cần tìm.

---

**Bài toán 4** *(Đề thi vô địch Ba Lan).* *Một đường gấp khúc nằm trong một hình vuông cạnh $50\text{ cm}$ có tính chất như sau: khoảng cách từ mỗi điểm của hình vuông đến đường gấp khúc không vượt quá $1$. Chứng minh rằng độ dài đường gấp khúc lớn hơn $1248\text{ cm}$.*

*Giải.* Ta tính diện tích lân cận bán kính $1$ của đường gấp khúc. Trước hết xét trường hợp đường gấp khúc gồm $2$ đoạn $A_1A_2$ và $A_2A_3$ (H.3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/136/figures/fig-06-h3.svg' | relative_url }}" alt="Hình 3: Lân cận bán kính 1 của đường gấp khúc hai đoạn A1A2A3 và hai tứ giác đối xứng A2BDC, A2EFG">
  <figcaption>Hình 3</figcaption>
</figure>

Để ý rằng diện tích hình quạt $A_2BC$ bé hơn diện tích tứ giác $A_2BDC$, mà hai tứ giác $A_2BDC$ và $A_2EFG$ đối xứng nhau qua $A_2$, do đó diện tích lân cận bán kính $1$ của $A_1A_2A_3$ sẽ bé hơn

$$\pi \cdot 1^2 + 2(A_1A_2 + A_2A_3).$$

Bằng quy nạp theo số đoạn thẳng của đường gấp khúc ta suy ra diện tích của lân cận bán kính $1$ của đường gấp khúc sẽ bé hơn $\pi + 2p$ (với $p$ là độ dài đường gấp khúc). Theo giả thiết lân cận này phủ kín hình vuông cạnh $50$, do đó diện tích lân cận phải lớn hơn diện tích hình vuông (theo nguyên lý 1).

Vậy $50^2 < \pi + 2p \iff p > 1250 - \pi/2 > 1248$ (đpcm).

---

Qua một vài ví dụ trên chắc các bạn đã có thể hình dung được phương pháp mà chúng tôi muốn giới thiệu với các bạn. Vậy mời bạn hãy thử sức với các bài tập sau, và liệu chúng ta có thể mở rộng phương pháp trên cho các bài toán trong không gian được không?

1. Trong một hình chữ nhật kích thước $20 \times 25$ có $120$ hình vuông đơn vị. Chứng minh rằng tồn tại hình tròn bán kính $1/2$ nằm trong hình chữ nhật mà không cắt hình vuông nào.
2. Chứng minh rằng một đa giác lồi diện tích $S$ chu vi $p$ bao giờ cũng chứa $1$ hình tròn bán kính $S/p$.
3. Trong một hình chữ nhật kích thước $15 \times 20$ có $57$ hình chữ nhật $1 \times 2$ đều có cạnh song song với cạnh của hình chữ nhật lớn. Chứng tỏ rằng tồn tại một hình vuông đơn vị nằm trong hình chữ nhật lớn cắt ít nhất hai hình chữ nhật con.
4. Cho đa giác lồi $M$. Gọi $s$ là số ít nhất các hình tròn bán kính $1$ phủ kín $M$, $t$ là số nhiều nhất các hình tròn đôi một rời nhau có tâm thuộc $M$ và bán kính $1/2$. Chứng minh rằng $s \le t$.
