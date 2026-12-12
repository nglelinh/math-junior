---
layout: thtt_article
title: "Chuyện lí thú về \"chiều của không gian\""
slug: "07-chuyen-li-thu-ve-chieu-cua-khong-gian"
section: "Bạn có biết?"
author: "Phan Thanh Quang (Theo La Recherche)"
issue: 444
month: "06"
year: 2014
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/444/07-chuyen-li-thu-ve-chieu-cua-khong-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/photos/header-bancobiet.webp' | relative_url }}" alt="Bạn có biết?">
</figure>

*(Theo Tạp chí Science et Junior số tháng 4/2010 và La Recherche)*

Trong toán học, khái niệm **chiều của không gian** được định nghĩa như thế nào? Ba thế kỉ trước Công nguyên, trong bộ *Các yếu tố*, Euclid mô tả trực giác về điểm (không có thành phần), đường (chỉ có bề dài, không có bề rộng hay bề dày) và mặt — qua đó ngầm phân biệt không gian $0, 1, 2$ chiều (h. 1), còn không gian $3$ chiều thì ông coi là hiển nhiên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/figures/fig-07-hinh-1.svg' | relative_url }}" alt="Hình 1 — Điểm, Đường thẳng, Mặt phẳng">
  <figcaption>Hình 1</figcaption>
</figure>

### Cantor: Một điểm, đủ rồi!

Sang thế kỉ 17, René Descartes sáng tạo ra hệ tọa độ, biến số chiều thành **số tọa độ cần thiết** để xác định một điểm: $1$ tọa độ trên đường thẳng, $2$ tọa độ trên mặt phẳng, $3$ tọa độ trong không gian (h. 2), và tổng quát hóa lên không gian $4, 5, \dots, n$ chiều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/figures/fig-07-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tọa độ Descartes trong không gian ba chiều">
  <figcaption>Hình 2</figcaption>
</figure>

Tuy nhiên, năm 1887, nhà toán học **Georg Cantor** gây chấn động giới toán học khi phát hiện rằng có thể mã hóa một điểm trong hình vuông đơn vị (2 chiều) bằng **duy nhất một số thực**! Chẳng hạn, cặp tọa độ $(0{,}112341\dots;\; 0{,}21135\dots)$ có thể ghép xen kẽ các chữ số thập phân thành một số duy nhất $0{,}1211213345\dots$, tạo nên phép tương ứng 1–1 (và tương tự cho không gian $3, 4, \dots, n$ chiều). Chính Cantor đã viết cho Richard Dedekind: *"Tôi thấy nó mà tôi không tin vào nó"*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/photos/cantor-cartoon.webp' | relative_url }}" alt="Minh họa ghép xen kẽ chữ số thập phân của Cantor">
  <figcaption>Mã hóa hai tọa độ thành một số duy nhất theo Cantor</figcaption>
</figure>

### Dedekind: Đề nghị mới về chiều

Richard Dedekind trả lời Cantor bằng một định nghĩa tôpô chặt chẽ dựa trên phép phân chia:

- Một điểm ($0$ chiều) chia đường thẳng ($1$ chiều) thành hai phần rời nhau, nhưng không chia được mặt phẳng.
- Một đường thẳng ($1$ chiều) chia mặt phẳng ($2$ chiều) thành hai phần, nhưng không chia được không gian $3$ chiều.
- Một mặt phẳng ($2$ chiều) chia không gian $3$ chiều thành hai phần (h. 3), và tổng quát, để phân chia không gian $n$ chiều cần một đối tượng $(n - 1)$ chiều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/figures/fig-07-hinh-3.svg' | relative_url }}" alt="Hình 3 — Mặt phẳng phân chia không gian ba chiều">
  <figcaption>Hình 3</figcaption>
</figure>

### Felix Hausdorff với định nghĩa chiều có tính cách mạng

Với sự ra đời của **hình học fractal** (những đối tượng có họa tiết lặp lại vô hạn ở mọi tỉ lệ), Felix Hausdorff đưa ra định nghĩa chiều dựa trên tỉ lệ phóng đại: khi phóng đại một vật lên $3$ lần, độ dài ($1$ chiều) tăng $3^1 = 3$ lần, diện tích ($2$ chiều) tăng $3^2 = 9$ lần, thể tích ($3$ chiều) tăng $3^3 = 27$ lần (h. 4). Tổng quát, đối tượng có số chiều $d$ khi phóng đại $3$ lần thì kích thước tăng $3^d$ lần.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/photos/chieu-hinh-4.webp' | relative_url }}" alt="Hình 4 — Phóng đại đoạn thẳng, hình vuông và hình lập phương lên 3 lần">
  <figcaption>Hình 4</figcaption>
</figure>

Áp dụng cho **đường cong Von Koch**: lấy một phần tư của đường cong và phóng đại lên $3$ lần thì thu được toàn bộ $4$ phần giống hệt nhau! Như vậy $3^d = 4$, suy ra đường cong Von Koch có số chiều phân số $d = \dfrac{\ln 4}{\ln 3} \approx 1{,}26$ — nằm giữa $1$ chiều và $2$ chiều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/figures/fig-07-von-koch.svg' | relative_url }}" alt="Đường cong fractal Von Koch">
  <figcaption>Đường cong Von Koch có số chiều khoảng $1{,}26$</figcaption>
</figure>

Ngày nay toán học có nhiều định nghĩa khác nhau về chiều, và tùy vào lĩnh vực nghiên cứu mà người ta lựa chọn định nghĩa phù hợp nhất.
