---
layout: thtt_article
title: "Đi tìm một lời giải đẹp"
slug: "08-di-tim-mot-loi-giai-dep"
section: "Diễn đàn dạy và học toán"
author: "Cao Trung Chinh (GV trường chuyên Hoàng Văn Thụ, Hòa Bình)"
issue: 280
month: "10"
year: 2000
magazine_pages: "10"
pages: "10"
lang: vi
permalink: /thtt/280/08-di-tim-mot-loi-giai-dep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/280/photos/banner-dien-dan.webp' | relative_url }}" alt="Diễn đàn Dạy và Học toán">
</figure>

Trong sách *Hình học lớp 12* của các tác giả Văn Như Cương, Tạ Mân, Trần Nguyệt Quang, có bài toán đáng chú ý (Bài tập 11 trang 65).

**Bài toán 1.** Tìm điều kiện cần và đủ để đường thẳng $(D): Ax + By + C = 0$ là tiếp tuyến của elíp $(E): \dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$.

*Cách giải 1.* Thông thường, bài toán 1 được giải theo trình tự sau:
- $(D), (E)$ tiếp xúc $\iff \begin{cases} Ax + By + C = 0 & (d) \\ \dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1 & (e) \end{cases}$ có nghiệm duy nhất.
- Vì $A^2 + B^2 \ne 0$ nên $A \ne 0$ hoặc $B \ne 0$.
  - Nếu $A \ne 0$ thì từ $(d)$ suy ra: $x = -\dfrac{B}{A}y - \dfrac{C}{A}$ $(d_a)$.
  - Nếu $B \ne 0$ thì từ $(d)$ suy ra: $y = -\dfrac{B}{A}$ — đúng ra $y = -\dfrac{A}{B}x - \dfrac{C}{B}$ $(d_b)$.
- Sau đó, tùy vào việc $A \ne 0$ hay $B \ne 0$ mà thế $(d_a)$ hay $(d_b)$ vào $(e)$ nhằm chuyển bài toán tìm điều kiện để hệ phương trình có nghiệm duy nhất thành bài toán tìm điều kiện để phương trình bậc hai có nghiệm kép.
- Cuối cùng, ta có kết quả: $(D)$ là tiếp tuyến của $(E) \iff a^2 A^2 + b^2 B^2 = C^2$.

Mặc dù, trong bài toán 1, vai trò của $x, y$ là bình đẳng nhưng sự bình đẳng này không được xem xét một cách đầy đủ trong suốt quá trình giải. Vì vậy, theo hướng giải trên, ta nhận được một lời giải đúng nhưng không đẹp.

Để khắc phục tình trạng này, tôi xin đưa ra một lời giải mới cho bài toán 1. Hi vọng rằng lời giải này phần nào thỏa mãn được mĩ cảm toán học của các bạn.

*Cách giải 2.* $(D)$ là tiếp tuyến của $(E)$
$$\iff \begin{cases} Ax + By + C = 0 \\ \dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1 \end{cases} \text{ có nghiệm duy nhất}$$
$$\iff \begin{cases} aA\left(\dfrac{x}{a}\right) + bB\left(\dfrac{y}{b}\right) + C = 0 \\ \left(\dfrac{x}{a}\right)^2 + \left(\dfrac{y}{b}\right)^2 = 1 \end{cases} \text{ có nghiệm duy nhất}$$
$$\iff \begin{cases} aAX + bBY + C = 0 & (\Delta) \\ X^2 + Y^2 = 1 & (T) \end{cases} \text{ có nghiệm duy nhất, trong đó } X = \frac{x}{a} \text{ và } Y = \frac{y}{b}.$$
$$\iff \text{Đường thẳng } (\Delta) \text{ và đường tròn } (T) \text{ tiếp xúc}$$
$$\iff \text{Khoảng cách từ điểm } (0, 0) \text{ đến đường thẳng } (\Delta) \text{ bằng } 1$$
$$\iff \frac{|C|}{\sqrt{a^2 A^2 + b^2 B^2}} = 1 \iff a^2 A^2 + b^2 B^2 = C^2.$$

Bài toán 1 đã được giải quyết với một lời giải hoàn toàn mới. Trong lời giải này, sự bình đẳng của $x$ và $y$ được duy trì trong suốt quá trình giải. Việc đặt ẩn mới $X = x/a$ và $Y = y/b$ đã chuyển bài toán xét tiếp tuyến của elíp về xét tiếp tuyến của đường tròn. Với cách tiếp cận trên, bạn cũng sẽ tìm được một lời giải đẹp cho bài toán tương tự sau.

**Bài toán 2.** Tìm điều kiện cần và đủ để đường thẳng $(D): Ax + By + C = 0$ là tiếp tuyến của hypebol $(H): \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$.

Chúc các bạn thành công.

---

**Đón đọc TH&TT số 281 (Tháng 11/2000):** Kết quả Cuộc thi giải toán và vật lí năm học 1999–2000 trên tạp chí; Đề thi tuyển sinh môn toán Đại học Quốc gia Hà Nội, khối A, năm 2000; Khai thác các cách chứng minh bất đẳng thức; Một phương pháp giải toán cực trị hình học; Hoa La Canh — Nhà toán học lỗi lạc của Trung Quốc và thế giới. *(TH&TT)*
