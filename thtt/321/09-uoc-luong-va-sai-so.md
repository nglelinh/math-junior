---
layout: thtt_article
title: "Ước lượng và sai số"
slug: "09-uoc-luong-va-sai-so"
section: "Tính toán cách nào?"
author: "Vũ Kim Thủy"
issue: 321
month: "03"
year: 2004
magazine_pages: "8–10"
pages: "8–10"
lang: vi
permalink: /thtt/321/09-uoc-luong-va-sai-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/photos/banner-tinh-toan-cach-nao.webp' | relative_url }}" alt="Chuyên mục Tính toán cách nào?">
</figure>

Trong kĩ thuật cũng như trong đời sống hàng ngày ta thường phải đo hoặc tính độ dài, diện tích, thể tích của nhiều hình, nhiều vật. Tùy dụng cụ đo, yêu cầu của công việc, cách đọc kết quả hay do cách làm tròn mà ta có các kết quả khác nhau. Tuy nhiên, *người ta vẫn công nhận có một giá trị thực của mỗi vật*. Ví dụ kích thước của một tờ tạp chí là $19 \times 27\text{cm}$, một viên gạch lát nền là $30 \times 30\text{cm}$.

Còn sai số chính là hiệu giữa giá trị thực và giá trị đo được hoặc ngược lại (Sai số luôn là số dương).

Phần trăm của sai số (so với giá trị thực) được tính bằng:
$$\frac{\text{sai số}}{\text{giá trị thực}} \times 100\%.$$

### 1) Ước lượng diện tích của hình bao bởi một đồ thị đơn giản

Có hai phương pháp chính dùng để ước lượng.

#### $\alpha$) Phương pháp đếm số hình vuông

- **Cách 1:**
  - i) Đặt hình cần ước lượng diện tích vào lưới hình vuông.
  - ii) Đếm số hình vuông đơn vị nguyên vẹn bên trong đường biên. (Diện tích của mỗi hình vuông đã biết).
  - iii) Cộng với số hình lớn hơn một nửa hình vuông nằm trong đường biên, từ đó suy ra kết quả.

*Ví dụ:* Diện tích của hình $H$ (hình 1) bằng $24$ diện tích hình vuông.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/uoc-luong-hinh-1-luoi-o-vuong.svg' | relative_url }}" alt="Hình 1: Ước lượng diện tích hình H và hình K trên lưới ô vuông">
  <figcaption>Hình 1</figcaption>
</figure>

- **Cách 2:**
  - i) Đếm số hình vuông nguyên vẹn trong đường biên (chẳng hạn hình $K$, đường liền).
  - ii) Đếm số hình vuông nguyên vẹn trong hình $K'$ (đường chấm chấm, gồm cả các ô có dính đến hình, không nằm trọn vẹn trong $K$).
  - iii) Tính trung bình cộng diện tích của hai kết quả trên.

*Dĩ nhiên số hình vuông phải phù hợp, không quá ít, quá nhiều.*

#### $\beta$) Phương pháp tính tổng các hình thang

Chia diện tích cần tính dưới đường cong $y = f(x)$ thành $n$ hình kiểu hình thang cùng chiều cao là $h$ (hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/uoc-luong-hinh-2-tong-hinh-thang.svg' | relative_url }}" alt="Hình 2: Chia diện tích dưới đường cong y = f(x) thành các hình thang chiều cao h">
  <figcaption>Hình 2</figcaption>
</figure>

Để tính diện tích hình $OABC$ ta tính tổng diện tích các hình thang:
$$= \frac{1}{2} h [(y_0 + y_n) + 2(y_1 + y_2 + \dots + y_{n-1})]$$
$$= \frac{1}{2}(\text{chiều cao chung})[(\text{tổng của hai tung độ đầu mút}) + 2(\text{tổng của các tung độ còn lại})].$$

Còn nhiều bài tập có sự liên quan đến các đồ thị và ước lượng.

### 2) Đồ thị Quãng đường – Thời gian

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/uoc-luong-hinh-3-do-thi-quang-duong.svg' | relative_url }}" alt="Hình 3a và 3b: Đồ thị Quãng đường – Thời gian">
  <figcaption>Hình 3a và Hình 3b</figcaption>
</figure>

- i) Hệ số góc của đồ thị quãng đường – thời gian là vận tốc chuyển động của vật thể.
- ii) Đường thẳng biểu thị chuyển động với vận tốc đều (hình 3a).
- iii) Đường cong biểu thị chuyển động có vận tốc thay đổi (hình 3b).
- iv) Đường thẳng song song với trục thời gian biểu thị trạng thái nghỉ của vật (hình 3a).
- v) $\text{Vận tốc trung bình} = \dfrac{\text{Tổng quãng đường}}{\text{Thời gian}}$.

### 3) Đồ thị Vận tốc – Thời gian

Khác với bài toán trên, đồ thị này có trục tung biểu thị vận tốc.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/uoc-luong-hinh-4-do-thi-van-toc.svg' | relative_url }}" alt="Hình 4a và 4b: Đồ thị Vận tốc – Thời gian">
  <figcaption>Hình 4a và Hình 4b</figcaption>
</figure>

- i) Hệ số góc của đồ thị vận tốc – thời gian là gia tốc của chuyển động của vật thể.
- ii) Đường thẳng biểu diễn chuyển động có gia tốc đều (hình 4a).
- iii) Đường cong biểu thị chuyển động có gia tốc thay đổi (hình 4b).
- iv) Đường thẳng song song với trục thời gian biểu thị chuyển động có vận tốc đều (hình 4a).
- v) Diện tích nằm dưới đồ thị và được giới hạn bởi trục hoành biểu diễn tổng quãng đường đã đi trong thời gian đã cho ($S$ trong hình 4a).

### 4) Các bài tập áp dụng

**Bài 1.** Hình vẽ biểu thị một miếng bìa hình chữ nhật dài $17\text{cm}$ rộng $8\text{cm}$. Cắt từ 4 góc của hình chữ nhật hình vuông cạnh $x$ để gấp tấm bìa còn lại thành hình hộp chữ nhật không có nắp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/uoc-luong-hinh-5-mieng-bia.svg' | relative_url }}" alt="Hình 5: Miếng bìa hình chữ nhật 17cm x 8cm cắt 4 góc vuông cạnh x">
  <figcaption>Hình 5</figcaption>
</figure>

- i) Chứng tỏ rằng thể tích của hình hộp là $V = 2x(17 - 2x)(4 - x)\text{cm}^3$.
- ii) Sử dụng $4\text{cm}$ để biểu diễn $1$ đơn vị trên trục hoành và $2\text{cm}$ để biểu diễn $20\text{cm}$ đơn vị trên trục tung. Hãy vẽ đồ thị của hàm $y = 2x(17 - 2x)(4 - x)$ với $x$ trong khoảng $0 \le x \le 4$.
- iii) Sử dụng đồ thị để ước lượng thể tích của hộp có chiều cao $2{,}3\text{cm}$.
- iv) Sử dụng đồ thị để ước lượng thể tích lớn nhất có thể của hộp.
- v) Sử dụng đồ thị để ước lượng thể tích của hộp có chiều dài $15{,}2\text{cm}$.

*Hướng dẫn giải.*
- i) Bạn đọc tự làm.
- ii)

| $x$ | 0 | 0,5 | 1 | 1,5 | 2 | 2,5 | 3 | 3,5 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ | 0 | 56 | 90 | 105 | 104 | 90 | 66 | 35 | 0 |

Câu này chú ý chỉ vẽ ứng với $x$ từ $0$ đến $4$. Xem hình 6. (Do khuôn khổ tờ báo, hình vẽ đã thu nhỏ lại. Khi làm bài bạn cần vẽ đúng tỉ lệ đề yêu cầu).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/uoc-luong-hinh-6-do-thi-the-tich.svg' | relative_url }}" alt="Hình 6: Đồ thị hàm y = 2x(17-2x)(4-x) trên đoạn [0, 4]">
  <figcaption>Hình 6</figcaption>
</figure>

- iii) Từ đồ thị ta có $V = 96\text{cm}^3$ khi $x = 2{,}3$.
- iv) Từ đồ thị ta ước lượng thể tích hộp lớn nhất có thể là $108\text{cm}^3$.
- v) Chiều dài hộp là $15{,}2$ thì chiều rộng hình vuông là $x = \dfrac{17 - 15{,}2}{2} = 0{,}9$. Từ đồ thị thể tích hộp ứng với chiều dài $15{,}2$ là $86\text{cm}^3$. Bạn thử kiểm tra sai số của việc ước lượng trong trường hợp này (so với kết quả mà bạn tính đúng bằng phương pháp khác).

**Bài 2.** Hình 7 biểu diễn đồ thị của $y = 3 + 13x - 4x^2$ và $y = 4x - 9$ ứng với $-2 \le x \le 5$. Giao điểm của chúng là $P$ và $Q$.

- i) Ước lượng nghiệm của hai phương trình sau đúng đến một chữ số thập phân:
  $$3 + 13x - 4x^2 = 0 \qquad (*)$$
  $$3 + 13x - 4x^2 = -10 \qquad (**)$$
- ii) Viết phương trình ẩn $x$ mà hoành độ các điểm $P$ và $Q$ là nghiệm của nó.
- iii) Tìm hệ số góc của đồ thị $y = 3 + 13x - 4x^2$ tại điểm $P$ bằng cách vẽ tiếp tuyến với đồ thị.
- iv) Ước lượng diện tích giữa đồ thị $y = 3 + 13x - 4x^2$ và trục hoành, các đường thẳng $x = 0$ và $x = 2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/uoc-luong-hinh-7-parabol-duong-thang.svg' | relative_url }}" alt="Hình 7: Đồ thị y = 3 + 13x - 4x^2 và y = 4x - 9">
  <figcaption>Hình 7</figcaption>
</figure>

*Hướng dẫn giải.*
- i) Tìm giao điểm của đường cong với trục hoành. Nghiệm của PT $(*)$ là $3{,}5$ và $-0{,}2$. Tìm hoành độ của đường cong với đường thẳng $y = -10$. Nghiệm của PT $(**)$ là $-0{,}8$ và $4{,}1$.
- ii) Hoành độ hai điểm $P$ và $Q$ thỏa mãn cả hai phương trình đường cong và đường thẳng. Vậy phương trình cần viết là $3 + 13x - 4x^2 = 4x - 9$ hay $4x^2 - 9x - 12 = 0$.
- iii) Kẻ tiếp tuyến qua $P$, cắt trục tung tại khoảng giá trị $47$, cắt trục hoành tại điểm $3{,}6$. Góc tạo với chiều dương trục hoành là góc tù nên hệ số góc có dấu âm. Kết quả $-13$ là hệ số góc cần tìm.
- iv) Phần nằm giữa đồ thị $y = 3 + 13x - 4x^2$ và trục hoành, đường $x = 0$ và $x = 2$ khoảng $8$ hình vuông. Diện tích hình vuông là $5 \times 0{,}5 = 2{,}5$. Nên diện tích phải tìm là $20$ đơn vị diện tích.

**Bài 3.** Một xe tải nhỏ từ trạng thái nghỉ chuyển động nhanh dần đều sau $8\text{s}$ thì đạt đến vận tốc $6\text{m/s}$. Sau đó nó chuyển động với vận tốc đều.

- i) Tìm gia tốc của xe tải trong $8\text{s}$ đầu tiên.
- ii) Tìm quãng đường đi của xe tải trong $20\text{s}$.
- iii) Một xe taxi bắt đầu từ cùng vị trí của xe tải, nhưng xuất phát sau $12\text{s}$ và chạy nhanh dần đều cho đến khi đuổi kịp xe tải. Biết rằng khi taxi đuổi kịp thì xe tải đã đi được $20\text{s}$. Tính vận tốc xe taxi tại thời điểm đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/uoc-luong-hinh-8-xe-tai-taxi.svg' | relative_url }}" alt="Hình 8: Đồ thị vận tốc – thời gian của xe tải và xe taxi">
  <figcaption>Hình 8</figcaption>
</figure>

*Hướng dẫn giải.*
- i) Gia tốc của xe tải trong $8\text{s}$ đầu là:
  $$\frac{6}{8} = 0{,}75 \left(\frac{\text{m}}{\text{s}^2}\right).$$
- ii) Quãng đường xe tải đi trong $20\text{s}$ bằng số chỉ diện tích hình thang:
  $$OABC = \frac{[(20 - 8) + 20] \times 6}{2} = 96\text{ (m)}.$$
- iii) Khi xe taxi đuổi kịp xe tải thì diện tích hình thang $OABC$ bằng diện tích tam giác $DEC$ (vì hai quãng đường bằng nhau). Quãng đường (diện tích) xe taxi đi được là $96\text{m}$, thời gian đi là $20 - 12 = 8\text{s}$. Vậy vận tốc taxi lúc đó là:
  $$DC = \frac{96 \times 2}{8} = 24 \left(\frac{\text{m}}{\text{s}}\right) \text{ (tính chiều cao của hình tam giác)}.$$

Khác với ví dụ ở bài 2, diện tích chỉ là gần đúng, ở bài này, việc tính quãng đường dựa trên đồ thị (mà cụ thể là diện tích nằm dưới đồ thị) cho một kết quả chính xác. Sở dĩ như vậy vì hình trong bài này bao bởi các đoạn thẳng.
