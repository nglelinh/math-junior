---
layout: thtt_article
title: "Giải trí toán học: Trò chơi tháng 7 — Giải đáp bài «Xóa những chữ số nào»"
slug: "14-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Nguyễn Văn Thiêm, Nam Hà"
issue: 277
month: "07"
year: 2000
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/277/14-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/photos/banner-giai-tri-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Trò chơi tháng 7

Lịch tháng 7 năm 2000 được biểu diễn trong hình chữ nhật $7 \times 6$ như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/giai-tri-lich-thang-7.svg' | relative_url }}" alt="Lịch tháng 7 năm 2000 trên lưới 7x6">
</figure>

Bạn hãy chia hình đó thành 2 miền bằng một đường gấp khúc sao cho có thể đặt miền này trùng khít với miền kia và tổng các số trong mỗi miền bằng nhau.

*NGUYỄN VĂN THIÊM (Sưu tầm)*

## Giải đáp bài «Xóa những chữ số nào»

Số chính phương chỉ có thể tận cùng là $0, 1, 4, 9, 6, 5$. Theo bài ra sau khi xóa thì số còn lại phải có 6 chữ số (với thứ tự giữ nguyên) nên số còn lại phải có tận cùng phải là $6$ hoặc $9$. Số có 6 chữ số còn lại chỉ có duy nhất là $123456$ không phải chính phương. Vậy chỉ còn khả năng chữ số tận cùng của số còn lại là $9$. Suy ra chữ số hàng chục phải chẵn.

Dễ thấy chữ số hàng chục chỉ có thể là $6$ hoặc $8$.

- Nếu chữ số hàng chục là $6$ thì ta còn phải xóa 1 trong 5 chữ số $1, 2, 3, 4, 5$. Vì số chính phương phải có dạng $3n$ hoặc $3n + 1$ ($n \in \mathbb{N}^*$) nên số còn lại có thể là $134569, 124569, 123469$. Cả 3 số này đều không chính phương.
- Nếu chữ số hàng chục là $8$. Số phải tìm là $\overline{abcd89} = x^2$. Ta có $351 \le x \le 675$ ở đó $x$ phải có tận cùng là $3$ hoặc $7$.
  - Nếu $x = \overline{ef3}$, ta có $\overline{ef3}$ cũng phải có dạng $3k$ hoặc $3k + 1$. Do $x^2$ có chữ số hàng chục là $8$ nên $f$ là $3$ hoặc $8$. Từ đó được các trường hợp:
    - $e = 3, f = 3$
    - $e = 4, f = 3, 8$
    - $e = 5, f = 8$
    - $e = 6, f = 3$
    Các trường hợp trên đều không thỏa mãn.
  - Nếu $x = \overline{ef7}$. Xét tương tự như trên được $x = 367$. Số chính phương là $134689 = 367^2$.

Vậy các chữ số phải xóa là $2, 5, 7$.

**Nhận xét.** Các bạn có bài giải tốt hơn cả là: *Trần Hải Minh* (Phú Thọ); *Nguyễn Văn Phúc* (Vĩnh Phúc); *Đỗ Minh Thành* (Nam Định); *Doãn Trọng Hoàn* (Thanh Hóa); *Võ Thị Quỳnh Đan* (Thừa Thiên – Huế); *Võ Xuân Minh* (Khánh Hòa); *Nguyễn Thị Hồng Hạnh* (Đắc Lắc); *Huỳnh Minh Hiếu* (Tp Hồ Chí Minh). Bạn *Trần Minh Quang* (Nghệ An) có lời giải viết bằng ngôn ngữ PASCAL. — *NAM HÀ*
