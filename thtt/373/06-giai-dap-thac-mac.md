---
layout: thtt_article
title: "Giải đáp thắc mắc"
slug: "06-giai-dap-thac-mac"
section: "Giải đáp thắc mắc"
author: "THTT"
issue: 373
month: "07"
year: 2008
magazine_pages: "13"
pages: "13"
lang: vi
permalink: /thtt/373/06-giai-dap-thac-mac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/photos/banner-giai-dap-thac-mac.webp' | relative_url }}" alt="Chuyên mục Giải đáp thắc mắc">
</figure>

### Câu hỏi (của bạn Hà Văn Toàn, 12G, THPT Mai Anh Tuấn, Nga Sơn, Thanh Hoá)

**Bài toán.** *Tìm hai điểm $A$ và $B$ thứ tự nằm trên hai đồ thị hàm số $y = x^2 + 8x + 13$ $(C_1)$ và $y = -3x^2 + 8x - 9$ $(C_2)$ sao cho khoảng cách $AB$ là ngắn nhất.*

Dạng toán này trong SGK chưa đề cập đến, em loay hoay mãi chưa biết cách giải như thế nào? Em mong toà soạn giải đáp giúp.

**Trả lời.** Do $A \in (C_1)$, $B \in (C_2)$ nên chúng có toạ độ $A(a ; a^2 + 8a + 13)$, $B(b ; -3b^2 + 8b - 9)$. Tiếp tuyến với $(C_1)$ tại $A$ là $d$ có vectơ pháp tuyến $\vec{n}_1 = (2a + 8 ; -1)$. Tiếp tuyến với $(C_2)$ tại $B$ là $d'$ có vectơ pháp tuyến $\vec{n}_2 = (-6b + 8 ; -1)$. Đoạn thẳng $AB$ là ngắn nhất khi và chỉ khi $d \parallel d'$ và $AB \perp d'$, dẫn đến HPT

$$\begin{cases} 2a + 8 = -6b + 8 \\ \dfrac{-6b + 8}{b - a} = \dfrac{-1}{-3b^2 - a^2 + 8b - 8a - 22} \end{cases} \Leftrightarrow \begin{cases} a = -3 \\ b = 1. \end{cases}$$

Tìm được $A(-3 ; -2)$ và $B(1 ; -4)$. Khoảng cách $AB$ là $2\sqrt{5}$.

Bạn có thể tham khảo thêm bài viết *Tính khoảng cách giữa hai hình* trong mục "khoảng cách giữa hai parabol" ở cùng số báo này.

### Trả lời Câu hỏi 2 (Đề bài toán đăng ở số 372)

Chọn 2 bánh xếp vào hộp thứ nhất, có $C_{12}^2$ cách. Với mỗi cách chọn bánh vào hộp thứ nhất, có $C_{10}^2$ cách chọn 2 bánh vào hộp thứ hai. Trừ 4 bánh đã chọn, có $C_8^2$ cách chọn 2 bánh vào hộp thứ ba. Trừ 6 bánh đã chọn, có $C_6^2$ cách chọn 2 bánh vào hộp thứ tư. Trừ 8 bánh đã chọn, có $C_4^2$ cách chọn 2 bánh vào hộp thứ năm. Trừ 10 bánh đã chọn, có $C_2^2$ cách chọn bánh vào hộp thứ sáu. Vì các hộp bánh giống nhau nên không cần phân biệt thứ tự giữa các hộp, do đó mỗi cách xếp như lập luận trên đã được lặp lại $6!$ lần. Vì vậy sẽ có

$$\frac{1}{6!} C_{12}^2 C_{10}^2 C_8^2 C_6^2 C_4^2 C_2^2 = 10395$$

cách xếp 12 bánh khác nhau vào 6 hộp giống nhau.

Hai cách giải của bài toán bạn Yến nêu ra đều sai. Tuyên dương bạn *Phan Bá Lộc*, khoá 2006–2009, THPT Hermann Gmeiner, Vinh, **Nghệ An** đã có đáp án đúng.
