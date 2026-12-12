---
layout: thtt_article
title: "Về một bài toán chọn Đội tuyển Việt Nam dự thi IMO 2012"
slug: "08-ve-mot-bai-toan-chon-doi-tuyen-viet-nam-du-thi-imo-2012"
section: "Bạn đọc tìm tòi"
author: "Vũ Đình Hòa (GV Trường ĐHSP Hà Nội)"
issue: 432
month: "06"
year: 2013
magazine_pages: "11, tiếp tr. 15"
pages: "11, 15"
lang: vi
permalink: /thtt/432/08-ve-mot-bai-toan-chon-doi-tuyen-viet-nam-du-thi-imo-2012/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/photos/header-ban-doc.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

**Bài toán 1 (Bài 2 Việt Nam – TST 2012).** *Trên cánh đồng hình chữ nhật $m \times n$ ô vuông ($m$ hàng, $n$ cột), ta đặt các máy tưới nước vào một số ô. Mỗi máy tưới được ô chứa nó, các ô chung cạnh với nó, và các ô cùng cột cách nó đúng một ô. Tính số máy ít nhất để tưới kín toàn bộ cánh đồng trong hai trường hợp:*
1) $m = 4$; $\qquad$ 2) $m = 3$.

**Lời giải** *(theo bạn Nguyễn Hùng Tâm, THPT chuyên Hà Nội – Amsterdam).* Kí hiệu số máy ít nhất là $S(m)$. Ta chứng minh $S(4) = n$ và $S(3) = \left[\dfrac{3n}{4}\right] + 1$.

Gọi $k$ là số cột không chứa máy nào (cột trống). Trên mỗi cột có từ $2$ máy trở lên, chọn $1$ máy làm *máy chính*, các máy còn lại gọi là *máy phụ*; đặt $l$ là tổng số máy phụ. Tổng số máy là $(n - k) + l$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-08-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bảng 4x4 với 2 cột trống và 2 máy phụ">
  <figcaption>Hình 1: Với $k = 2$ cột trống và $2$ máy phụ trên cột 3</figcaption>
</figure>

1) **Trường hợp $m = 4$:** Nếu $k = 0$ thì cần ít nhất $n$ máy. Với mỗi cột trống, hai cột kề nó phải có tổng cộng ít nhất $2$ máy phụ (để tưới đủ $4$ ô của cột trống). Mỗi máy phụ kề tối đa $2$ cột trống nên $l \ge k$, suy ra số máy dùng ít nhất là $(n - k) + l \ge n$. Ngược lại, đặt $n$ máy ở hàng thứ hai của mỗi cột là tưới kín cả cánh đồng. Vậy $S(4) = n$.

2) **Trường hợp $m = 3$:** Hai cột kề một cột trống có tổng số máy phụ $\ge 1$, mà mỗi máy phụ kề tối đa $2$ cột trống nên

$$l \ge \frac{k}{2}, \tag{1}$$

suy ra

$$S(3) = (n - k) + l \ge n - \frac{k}{2}. \tag{2}$$

Mặt khác, mỗi máy tưới tối đa $5$ ô. Đếm số cặp $(a, b)$ với máy $a$ tưới ô $b$: ta có $5S(3) \ge S$. Mọi ô đều được tưới ít nhất $1$ lần ($3n$ ô), riêng $3l$ ô trên các cột có máy phụ được tưới bởi cả máy chính lẫn máy phụ, nên $5S(3) \ge 3n + 3l \ge 3n + \dfrac{3k}{2}$ $\qquad (3)$.

Nhân $(2)$ với $3$ rồi cộng $(3)$ được $8S(3) \ge 6n \implies S(3) \ge \dfrac{3n}{4}$. Đẳng thức không thể xảy ra (vì khi đó $4 \mid n$, mọi máy tưới đúng $5$ ô và không còn ô dư để tưới cột trống ở biên). Do đó $S(3) \ge \left[\dfrac{3n}{4}\right] + 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-08-hinh-2.svg' | relative_url }}" alt="Hình 2 — Cách bố trí trên khối 3x5">
  <figcaption>Hình 2: Khối $3 \times 5$ để ghép và cắt ra cấu hình $\left[\dfrac{3n}{4}\right] + 1$ máy cho bảng $3 \times n$</figcaption>
</figure>

Ngược lại, ghép liên tiếp các khối $3 \times 5$ như Hình 2 (hoặc chu kì $4$ cột với $3$ máy), cắt lấy $n$ cột đầu; nếu cột cuối còn trống (khi $n = 4t$ hoặc $4t + 2$) thì đặt thêm $1$ máy vào đó để đạt đúng $\left[\dfrac{3n}{4}\right] + 1$ máy. $\blacksquare$

### Bài tập tự luyện

**Bài toán 2 (IMO 2001).** Cho số nguyên lẻ $n > 1$ và các số nguyên $k_1, k_2, \dots, k_n$. Với mỗi hoán vị $a = (a_1, \dots, a_n)$ của $(1, \dots, n)$, đặt $S(a) = \sum_{i=1}^n k_i a_i$. Chứng minh tồn tại hai hoán vị phân biệt $b, c$ sao cho $n! \mid \bigl(S(b) - S(c)\bigr)$.

**Bài toán 3 (IMO 1998).** Một kì thi có $a$ thí sinh và $b$ giám khảo ($b$ lẻ, $b \ge 3$). Mỗi giám khảo chấm mỗi thí sinh đỗ hoặc trượt. Biết hai giám khảo bất kì có kết luận giống nhau trên nhiều nhất $k$ thí sinh. Chứng minh $\dfrac{k}{a} \ge \dfrac{b-1}{2b}$.
