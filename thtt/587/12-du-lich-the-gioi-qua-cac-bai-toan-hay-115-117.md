---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 115 – Đề bài toán 117)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-115-117"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 587
month: 5
year: 2026
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/587/du-lich-the-gioi-qua-cac-bai-toan-hay-115-117/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 115 (Olympic Bulgari, vòng 3, 1997)

*Tìm tất cả các số tự nhiên $$a, b, c$$ khác $$0$$ sao cho các nghiệm của các phương trình*

$$x^2 - 2ax + b = 0; \qquad x^2 - 2bx + c = 0; \qquad x^2 - 2cx + a = 0$$

*đều là các số tự nhiên.*

**Lời giải.** Gọi $$(x_1, x_2)$$, $$(x_3, x_4)$$, $$(x_5, x_6)$$ lần lượt là các nghiệm của phương trình thứ nhất, phương trình thứ hai, phương trình thứ ba và giả sử chúng đều là các số tự nhiên.

Giả sử $$x_i \ge 2$$, với mọi $$i = 1, 2, \dots, 6$$. Khi đó ta có $$x_i + x_j \le x_ix_j$$ $$(*)$$, $$\forall i, j = 1, 2, \dots, 6$$; $$i \ne j$$. Thật vậy, do $$x_i \ge 2, x_j \ge 2$$ nên $$(x_i - 2)(x_j - 2) \ge 0 \Leftrightarrow x_ix_j \ge 2(x_i + x_j) - 4$$. Nhưng ta có $$2(x_i + x_j) - 4 \ge x_i + x_j \Leftrightarrow x_i + x_j \ge 4$$. Bất đẳng thức cuối luôn đúng do $$x_i \ge 2, x_j \ge 2$$. Vậy $$(*)$$ được chứng minh.

Từ $$(*)$$ suy ra:

$$2a = x_1 + x_2 \le x_1x_2 = b; \qquad 2b = x_3 + x_4 \le x_3x_4 = c; \qquad 2c = x_5 + x_6 \le x_5x_6 = a.$$

Suy ra $$2(a + b + c) \le a + b + c \Leftrightarrow a + b + c = 0$$. Do $$a, b, c$$ là các số tự nhiên khác $$0$$ nên đẳng thức $$a + b + c = 0$$ không thể xảy ra. Vậy giả sử $$x_i \ge 2$$ với mọi $$i = 1, 2, \dots, 6$$ là sai, suy ra trong các số $$x_i$$ ($$i = 1, 2, \dots, 6$$) có ít nhất một số $$x_l < 2$$. Số $$x_l$$ không thể bằng $$0$$ vì nếu không do $$x_l$$ là nghiệm của một trong ba phương trình đã cho nên một trong ba số $$a, b, c$$ sẽ bằng $$0$$, trái với giả thiết $$a, b, c$$ khác $$0$$. Do vậy $$x_l = 1$$. Không mất tính tổng quát giả sử $$x_1 = 1$$. Khi đó $$1 - 2a + b = 0$$.

Nếu $$x_i \ge 2$$ với mọi $$i = 3, 4, 5, 6$$ thì theo $$(*)$$ ta có:

$$2(b + c) = (x_3 + x_4) + (x_5 + x_6) \le x_3x_4 + x_5x_6 = c + a \Leftrightarrow 2b + c \le a \Leftrightarrow 2(2a - 1) + c \le a \Leftrightarrow 3a + c \le 2.$$

Bất đẳng thức cuối không thể xảy ra vì $$a, b, c$$ là các số tự nhiên khác $$0$$. Do đó trong các số $$x_3, x_4, x_5, x_6$$ có ít nhất một số bằng $$1$$. Giả sử $$x_3 = 1$$. Khi đó ta có $$1 - 2b + c = 0$$.

Bây giờ giả sử $$x_5 \ge 2$$ và $$x_6 \ge 2$$. Theo $$(*)$$ ta có:

$$2c = x_5 + x_6 \le x_5x_6 = a \Leftrightarrow 2(2b - 1) \le a \Leftrightarrow 4b - 2 \le a \Leftrightarrow 4(2a - 1) - 2 \le a \Leftrightarrow 7a \le 6.$$

Bất đẳng thức cuối này không đúng do $$a$$ là số tự nhiên khác $$0$$. Vậy trong hai số $$x_5$$ và $$x_6$$ có ít nhất một số bằng $$1$$. Giả sử $$x_5 = 1$$. Khi đó $$1 - 2c + a = 0$$.

Đến đây ta có:

$$0 = (1 - 2a + b) + (1 - 2b + c) + (1 - 2c + a) \Leftrightarrow a + b + c = 3.$$

Mà $$a, b, c$$ là các số tự nhiên khác $$0$$ nên ta có $$a = b = c = 1$$. Thử lại, với $$a = b = c = 1$$ ta thấy ba phương trình đều có nghiệm kép là số tự nhiên $$x = 1$$. Vậy $$a = b = c = 1$$ là các số tự nhiên cần tìm.

*Nhận xét.* Các bạn Vũ Tuấn Minh (Phú Thọ), Phùng Quang Minh (Thanh Hóa), Vũ Đức Duy (TP. Hồ Chí Minh), Nguyễn Hùng Cường (Gia Lai) đã có lời giải đúng cho bài toán này.

*Như Hoàng (Hà Nội)*

## Đề Bài toán 117

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30/6/2026.*

**Bài toán 117.** *Tìm tất cả các nghiệm nguyên của phương trình:*

$$x^3 + (x + 1)^3 + (x + 2)^3 + \dots + (x + 7)^3 = y^3.$$

*Khánh Hữu (Hà Nội)*
