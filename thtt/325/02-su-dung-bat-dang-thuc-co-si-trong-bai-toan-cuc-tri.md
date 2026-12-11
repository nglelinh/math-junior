---
layout: thtt_article
title: "Sử dụng bất đẳng thức Cô-si trong bài toán cực trị"
slug: "02-su-dung-bat-dang-thuc-co-si-trong-bai-toan-cuc-tri"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Ngọc Khoa"
issue: 325
month: "07"
year: 2004
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/325/02-su-dung-bat-dang-thuc-co-si-trong-bai-toan-cuc-tri/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Phần lớn học sinh "rất ngại" phải "chạm trán" với bài toán cực trị. Nguyên nhân chủ quan là các em không định hướng được cách giải, nguyên nhân khách quan là tính đa dạng của bài toán. Trong khi đó kiến thức và thời lượng mà các em được truyền thụ trong trường phổ thông lại quá sơ sài chỉ với bất đẳng thức (BĐT) Cô-si và BĐT chứa dấu giá trị tuyệt đối. Vì vậy việc rèn luyện kĩ năng sử dụng BĐT Cô-si là rất cần thiết. Bài viết này nêu một phương pháp sử dụng BĐT Cô-si để giải một số bài toán cực trị trong phạm vi chương trình Trung học cơ sở. Kí hiệu giá trị nhỏ nhất của biểu thức là $\operatorname{Min}$, lớn nhất là $\operatorname{Max}$.

### Bài toán 1

*Cho $a, b, c \ge 0$, $a + b + c = 3$. Tính:*

1) $\operatorname{Min}(a^3 + b^3 + c^3)$

2) $\operatorname{Min}(a^3 + 64b^3 + c^3)$

3) $\operatorname{Max}(\sqrt[3]{ab} + \sqrt[3]{ac} + \sqrt[3]{bc})$

4) $\operatorname{Max}(\sqrt{ab} + 2\sqrt{ac} + \sqrt{bc})$

**Lời giải.**

**1)** Ta viết:
$$a^3 + b^3 + c^3 = (a^3 + 1 + 1) + (b^3 + 1 + 1) + (c^3 + 1 + 1) - 6.$$

Theo BĐT Cô-si: $a^3 + 1 + 1 \ge 3a$; $b^3 + 1 + 1 \ge 3b$; $c^3 + 1 + 1 \ge 3c$. Suy ra:
$$a^3 + b^3 + c^3 \ge 3(a + b + c) - 6 = 3. \tag{1}$$

Đẳng thức xảy ra khi $a = b = c = 1$.

Vậy $\operatorname{Min}(a^3 + b^3 + c^3) = 3$.

*Nhận xét:* Việc làm xuất hiện $a + b + c$ đảm bảo cho vế phải của $(1)$ là hằng số.

**2)** Ta biến đổi:
$$a^3 + 64b^3 + c^3 = \left(a^3 + \frac{24^3}{17^3} + \frac{24^3}{17^3}\right) + \left(64b^3 + \frac{12^3}{17^3} + \frac{12^3}{17^3}\right) + \left(c^3 + \frac{24^3}{17^3} + \frac{24^3}{17^3}\right) - 2 \times \frac{12^3}{17^2}.$$

Theo BĐT Cô-si:
$$a^3 + \frac{24^3}{17^3} + \frac{24^3}{17^3} \ge 3 \times \frac{24^2}{17^2} \times a, \tag{2}$$
$$64b^3 + \frac{12^3}{17^3} + \frac{12^3}{17^3} \ge 3 \times \frac{12^2}{17^2} \times 4b, \tag{3}$$
$$c^3 + \frac{24^3}{17^3} + \frac{24^3}{17^3} \ge 3 \times \frac{24^2}{17^2} \times c. \tag{4}$$

Từ $(2), (3), (4)$ suy ra:
$$a^3 + 64b^3 + c^3 \ge 3 \times \frac{24^2}{17^2}(a + b + c) - 2 \times \frac{12^3}{17^2} = \frac{12^3}{17^2}. \tag{5}$$

Đẳng thức xảy ra khi:
$$\begin{cases} a = c = \dfrac{24}{17}, \\ b = \dfrac{3}{17}. \end{cases}$$

Vậy $\operatorname{Min}(a^3 + 64b^3 + c^3) = \dfrac{12^3}{17^2}$.

Hẳn các bạn không khỏi thắc mắc về lời giải có vẻ như thiếu tự nhiên trên! Ở đây vai trò $a, c$ như nhau, ta đưa vào các tham số $\alpha, \beta$ dương và biến đổi:
$$a^3 + 64b^3 + c^3 = (a^3 + \alpha^3 + \alpha^3) + (64b^3 + \beta^3 + \beta^3) + (c^3 + \alpha^3 + \alpha^3) - 4\alpha^3 - 2\beta^3.$$

Áp dụng BĐT Cô-si cho 3 số hạng trong các dấu ngoặc, ta có:
$$a^3 + 64b^3 + c^3 \ge 3\alpha^2 a + 3 \times 4\beta^2 b + 3\alpha^2 c - 4\alpha^3 - 2\beta^3. \tag{*}$$

Đẳng thức xảy ra khi:
$$\begin{cases} a = c = \alpha \\ b = \beta/4 \\ a + b + c = 3 \end{cases} \Rightarrow 2\alpha + \frac{\beta}{4} = 3.$$

Mặt khác để biểu diễn vế phải của $(*)$ theo $a + b + c$, thì các hệ số $3\alpha^2$, $3 \times 4\beta^2$, $3\alpha^2$ phải bằng nhau, lúc đó $\alpha, \beta$ phải thỏa mãn...

*(Ghi chú số hóa: Trong bản lưu trữ ảnh quét của THTT số 325, trang 2 gốc bị quét lặp trang 27 nên phần tiếp theo của bài viết ở trang 2 hiện chưa có trong nguồn số hóa.)*
