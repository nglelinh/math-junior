---
layout: thtt_article
title: "Dãy Fibonacci trong thị trường chứng khoán"
slug: "07-day-fibonacci-trong-thi-truong-chung-khoan"
section: "Toán học & Đời sống"
author: "Lê Hồ Quý (GV THPT Duy Tân, Kon Tum)"
issue: 434
month: "8"
year: 2013
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/434/07-day-fibonacci-trong-thi-truong-chung-khoan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/photos/header-toan-hoc-doi-song.webp' | relative_url }}" alt="Toán học & Đời sống — Dãy Fibonacci trong thị trường chứng khoán">
</figure>

Dãy Fibonacci $(f_n)$ được viết dưới dạng khai triển $1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, \dots$ có tính chất $f_0 = f_1 = 1$, $f_n = f_{n-1} + f_{n-2}$ với mọi $n \ge 2$. Tỉ số $\varphi = \dfrac{f_{n+1}}{f_n} \approx 1,618$ ($n \ge 8$) thường được gọi là tỉ lệ vàng. Ứng dụng của dãy Fibonacci trong toán học được đề cập khá nhiều trong các giáo trình về dãy số. Bài viết này, xin giới thiệu một số ứng dụng của dãy Fibonacci trong thị trường chứng khoán.

Khi sử dụng phân tích kĩ thuật, "tỉ lệ vàng" thường được diễn giải theo ba giá trị phần trăm: $38{,}2\%$, $50\%$ và $61{,}8\%$. Nhiều tỉ lệ khác có thể được sử dụng khi cần thiết, như $23{,}6\%$, $161{,}8\%$, $261{,}8\%$, $423\%$, ...

Các tỉ lệ trên đều được rút ra từ dãy Fibonacci $(f_n)$, bằng cách:
- $f_1 : f_2 = 1 : 2 = 50\%$
- $f_n : f_{n+1} \approx 0{,}618 = 61{,}8\%$
- $f_n : f_{n+2} \approx 0{,}382 = 38{,}2\%$
- $f_n : f_{n+3} \approx 0{,}236 = 23{,}6\%$
- $f_{n+1} : f_n \approx 1{,}618 = 161{,}8\%$
- $f_{n+2} : f_n \approx 2{,}618 = 261{,}8\%$
- $f_{n+3} : f_n \approx 4{,}236 = 423{,}6\%$.

Có bốn phương pháp chính trong việc áp dụng dãy Fibonacci trong tài chính: *Arcs*, *Retracements*, *Fans* và *Time Zones*.

## 1. Fibonacci Arcs (FA – Fibonacci hình cung)
Được thiết lập như sau: Đầu tiên, đường xu hướng được vẽ nối hai điểm có mức giá cao nhất và thấp nhất của giai đoạn phân tích. Sau đó, vẽ ba nửa đường tròn đồng tâm, với tâm là điểm có mức giá cao nhất và cắt đường xu hướng tại các mức Fibonacci $38{,}2\%$, $50{,}0\%$, $61{,}8\%$.

FA dùng để dự đoán mức hỗ trợ và kháng cự khi đồ thị giá tiếp cận với đường cong.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/photos/chart-fibonacci-1.webp' | relative_url }}" alt="Hình 1 — Đồ thị giá Đồng Bảng Anh với Fibonacci Arcs">
  <figcaption>Hình 1</figcaption>
</figure>

Lưu ý rằng, đồ thị giá cắt đường FA tại điểm nào còn tùy thuộc vào kích cỡ của đồ thị, nói cách khác đường FA được vẽ lên đồ thị nên nó có mối tương quan với kích cỡ cân đối của đồ thị trên màn hình máy vi tính hoặc trên giấy. Đồ thị giá của Đồng Bảng Anh (h. 1) mô tả cách mà đường FA tìm ra các điểm hỗ trợ và kháng cự (điểm A, B, C).

## 2. Fibonacci Fans (FF – Fibonacci hình quạt)
Được thiết lập như sau: Đường xu hướng được vẽ đi qua hai điểm giá cao nhất và thấp nhất của giai đoạn phân tích. Sau đó, một đường thẳng đứng "vô hình" sẽ được vẽ qua điểm giá cao nhất. Tiếp theo đó, ba đường chéo sẽ được vẽ từ điểm giá thấp nhất cắt đường thẳng đứng "vô hình" tại ba mức $38{,}2\%$, $50{,}0\%$, $61{,}8\%$. Đồ thị (h. 2) của Công ty Texaco cho thấy các ngưỡng hỗ trợ/kháng cự trên đường FF.

Ta có thể thấy khi đồ thị giá gặp đường FF cao nhất (điểm A), đồ thị giá không thể vượt qua đường FF trong nhiều ngày. Khi giá vừa vượt qua đường FF, nó liền rớt nhanh chóng đến điểm đáy trên đường FF thứ ba (điểm B và C) trước khi tìm được mức hỗ trợ. Cũng lưu ý rằng, khi giá di chuyển qua điểm đáy (điểm C), nó tăng một mạch tới điểm cao nhất (điểm D) trên đường FF thứ nhất và cũng là điểm kháng cự, sau đó rơi xuống điểm giữa trên đường FF thứ hai (điểm E) trước khi đổi chiều đi lên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/photos/chart-fibonacci-2.webp' | relative_url }}" alt="Hình 2 — Đồ thị giá Công ty Texaco với Fibonacci Fans">
  <figcaption>Hình 2</figcaption>
</figure>

Một kĩ thuật phổ biến là Fibonacci hình cung và Fibonacci hình quạt thường được vẽ trên cùng một đồ thị, theo dõi cả hai đường FA, FF rồi dự đoán mức hỗ trợ và kháng cự tại điểm giao nhau của hai đường này.

## 3. Fibonacci Retracements (FR – Fibonacci thoái lui)
Đầu tiên, đường xu hướng được xác định bằng cách vẽ đường thẳng đi qua hai điểm giá cao nhất và thấp nhất của đồ thị giá trong giai đoạn phân tích. Sau đó, chín đường nằm ngang được vẽ lên cắt đường xu hướng tại các mức Fibonacci $0{,}0\%$, $23{,}6\%$, $38{,}2\%$, $50\%$, $61{,}8\%$, $100\%$, $161{,}8\%$, $261{,}8\%$, và $423{,}6\%$ tương ứng với chiều cao tính từ điểm giá cao nhất đến thấp nhất (một số đường có thể không được vẽ ra khi nằm ngoài quy mô phân tích của đồ thị).

Sau khi tăng hoặc giảm mạnh giá thường quay trở về các mức trước đó, lặp lại phần lớn (cũng có khi là toàn bộ) xu hướng ban đầu. Khi giá đảo chiều, các mức hỗ trợ hoặc kháng cự mới nằm trên hoặc gần đường FR (xem đồ thị (h. 3) mức hỗ trợ và kháng cự xuất hiện tại đường Fibonacci $23{,}6\%$ và $38{,}2\%$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/photos/chart-fibonacci-3.webp' | relative_url }}" alt="Hình 3 — Đồ thị giá Eastman Kodak với Fibonacci Retracements">
  <figcaption>Hình 3</figcaption>
</figure>

## 4. Fibonacci Time Zones
Bao gồm một loạt các đường thẳng đứng sắp xếp theo trật tự của dãy Fibonacci $1, 2, 3, 5, 8, 13, 21, 34, \dots$ Những thay đổi lớn của giá thường nằm gần hoặc trên các đường thẳng đứng này (h. 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/photos/chart-fibonacci-4.webp' | relative_url }}" alt="Hình 4 — Đồ thị Dow Industrials với Fibonacci Time Zones">
  <figcaption>Hình 4</figcaption>
</figure>

Các kết quả nghiên cứu về Fibonacci này không có ý định làm kim chỉ nam cho việc xác định thời gian xâm nhập hoặc rút khỏi thị trường. Tuy nhiên, nó có thể hữu ích trong việc xác định vùng hỗ trợ và kháng cự. Đa phần các nhà đầu tư sử dụng kết hợp cả bốn phương pháp Fibonacci này để có thể đưa ra các mức dự đoán chính xác hơn. Một nhà phân tích có thể chỉ sử dụng Fibonacci Arcs và các điểm giao tại vùng hỗ trợ hoặc kháng cự. Nhiều người khác kết hợp các nghiên cứu về Fibonacci với các dạng thức phân tích kĩ thuật khác như "lí thuyết sóng Elliot" để dự đoán mức độ đảo ngược xu hướng sau mỗi bước sóng khác nhau.
