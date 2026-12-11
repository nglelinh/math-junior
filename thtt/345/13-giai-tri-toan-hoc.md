---
layout: thtt_article
title: "Giải đáp «Chia hình vuông thành 11 hình vuông nhỏ bằng nhau» & «Phép cộng lí thú»"
slug: "13-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Trần Cung (Hà Nội), Vân Khanh"
issue: 345
month: "03"
year: 2006
magazine_pages: "29–30"
pages: "29–30"
lang: vi
permalink: /thtt/345/13-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp: Chia hình vuông thành 11 hình vuông nhỏ bằng nhau

*(Đề đăng trong THTT số 342 tháng 12.2005)*

Từ định lí Pythagore $a^2 = b^2 + c^2$, một hình vuông cạnh $a$ có thể cắt ghép thành hai hình vuông cạnh $b, c$ có tổng diện tích bằng diện tích hình vuông ban đầu, và lặp lại quá trình này có thể chia thành $n$ hình vuông con tùy ý. Tuy nhiên cách làm thông thường dễ tạo ra quá nhiều mảnh vụn. Dưới đây là thuật toán tổng quát của TS. Nguyễn Hanh giúp thu được số mảnh cắt tối ưu hơn.

Kí hiệu $a$ là cạnh hình vuông $ABCD$, $b$ là cạnh hình vuông con (HVC), $n = 11$ là số HVC cần ghép. Từ $a^2 = 11b^2$ suy ra $a = \sqrt{11}\,b$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/giai-tri-chia-11-hinh-vuong.svg' | relative_url }}" alt="Hình vẽ chia hình vuông thành 11 hình vuông nhỏ bằng nhau">
</figure>

Trên hình vẽ có $AB \parallel A_1B_1 \parallel A_2B_2 \parallel A_3B_3$ và:

$$AD_1 = D_1D_2 = D_2D_3 = BB_1 = B_1B_2 = B_2B_3 = EC = \frac{a}{\sqrt{11}} = b.$$

Hai đoạn $A_3B_3$ và $DE$ cắt nhau tại $F$. Trên tia $FB_3$ lấy điểm định hướng (*guide point*) $G$ sao cho $FG = b$. Nối $AG$ cắt $A_1B_1$ tại $C_1$ và cắt $A_2B_2$ tại $E_2$. Các hình vuông con được xác định nhờ hệ các đường song song cách đều $AG, FE_1, D_1E_3, D_2C_3$.

Quan sát hình vẽ: hai dải ngang phía trên chứa sẵn 5 HVC nguyên vẹn. Ghép các mảnh đầu – cuối của 3 dải theo cặp $(1)$ với $(1')$, $(2)$ với $(2')$ thu thêm 2 HVC. Tiếp theo, tịnh tiến tam giác $A_3FD$ sang vị trí $B_2HE$ và tam giác $DEC$ sang vị trí $FHI$ sẽ tạo thêm 4 HVC nữa, tổng cộng đủ 11 HVC.

Với $n = 11$, phương pháp này chỉ cần **18 mảnh cắt**, ít hơn các phương pháp thông dụng (thường từ 20 mảnh trở lên).

*Bảng đối chiếu số mảnh cắt thu được của các phương pháp cắt ghép:*

| Số HVC cần ghép ($n$) | 3 | 6 | 7 | 11 | 14 | 19 | 22 | 23 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Các phương pháp thông dụng | $\ge 7$ | $\ge 11$ | $\ge 14$ | $\ge 20$ | $\ge 21$ | $\ge 30$ | $\ge 35$ | $\ge 34$ |
| Phương pháp đề xuất | 6 | 11 | 12 | 18 | 21 | 28 | 31 | 32 |

*Các bạn Trần Minh Hoàng (10 Toán, THPT chuyên Bến Tre) và Nguyễn Thị Hoàng My (10A1, THPT chuyên Lê Quý Đôn, TP. Quy Nhơn, Bình Định) có lời giải đúng được nhận tặng phẩm — Trần Cung (Hà Nội).*

## Phép cộng lí thú

Hãy điền các chữ số thập phân khác $0$ và $9$ vào các kí hiệu $x$ ở hình dưới để có phép cộng đúng sao cho các chữ số ở mỗi hàng đều phân biệt nhau, các chữ số ở mỗi cột đều phân biệt nhau:

$$\begin{array}{r}
x\,x\,x\,x\,x\,x\,x \\
+\; x\,x\,x\,x\,x\,x\,x\,x \\
\hline
x\,x\,x\,x\,x\,x\,x\,x
\end{array}$$

a) Bạn tìm được tổng số lớn nhất là bao nhiêu?

b) Bạn tìm được tổng số nhỏ nhất là bao nhiêu?

*Vân Khanh*
