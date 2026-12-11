---
layout: thtt_article
title: "Câu lạc bộ & Sai lầm ở đâu?"
slug: "09-cau-lac-bo-va-sai-lam-o-dau"
section: "Câu lạc bộ & Sai lầm ở đâu?"
author: "Hoài Thương, VKT, Ngọc Hiển, Trần Văn Tân"
issue: 303
month: "09"
year: 2002
magazine_pages: "22 & tiếp tr. 21"
pages: "22, 21"
lang: vi
permalink: /thtt/303/09-cau-lac-bo-va-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/photos/banner-clb.webp' | relative_url }}" alt="Chuyên mục Câu lạc bộ">
</figure>

## Cuộc chơi 2002: Ai biết nhiều hơn? — Kết quả: Lịch sử phát minh sáng chế

Các phát minh sáng chế, lớn hay nhỏ, nhiều khi bất ngờ lóe lên từ một cảm hứng thiên tài. Thông thường chúng đến đúng thời điểm và là kết quả của một quá trình hình thành lâu dài, theo đuổi hàng năm, thậm chí hàng thế kỉ. Giới thiệu với các bạn một số thiết bị văn phòng cùng với những nhà phát minh ra chúng qua bảng thống kê đúng dưới đây:

| Thiết bị | Năm ra đời | Nhà phát minh | Quê hương |
| :--- | :---: | :--- | :--- |
| Bút chì | 1794 | N. J. Conté (Công-tê) | Pháp |
| Bút máy | 1884 | L. E. Waterman (Oa-tơ-man) | Mỹ |
| Bút bi | 1939 | L. Biró (Bi-rô) | Hung-ga-ri |
| Máy tính quay tay | 1642 | Pascal Blaise (Pat-xcan) | Pháp |
| Máy chữ | 1867 | C. L. Sholes (Sâu-lơ) | Mỹ |

Các bạn sau có đáp án đúng được nhận tặng phẩm kì này: Nguyễn Đình Tùng (Sở GD–ĐT Bạc Liêu), Nguyễn Trung Kiên (9H, THCS Lê Quý Đôn, Cầu Giấy), Nguyễn Việt Dũng (11 Nga, THPT Hà Nội – Amsterdam), Nguyễn Thanh Thúy (10 Lý – Tin, THPT chuyên Lê Quý Đôn, Quảng Trị), Đinh Trang Quang (GV trường Tiểu học Cộng hòa, Chí Linh, Hải Dương). — **Hoài Thương**

## Quả đất - Số và Hình

1. Bạn yêu toán chắc cũng yêu các con số. Bạn hãy kể tên mười nước có dân số lớn nhất, mười nước có dân số nhỏ nhất thế giới cùng với số dân từng nước. Bạn hãy kể tên mười nước có diện tích lớn nhất, mười nước có diện tích nhỏ nhất thế giới cùng với diện tích từng nước.
2. Quả đất có dạng hình cầu, đường xích đạo chia nó thành Bắc bán cầu và Nam bán cầu. Bạn có biết con sông nào có thượng nguồn và cửa sông ở cùng một bán cầu còn khúc giữa sông lại nằm ở bán cầu khác?
3. Đường kinh tuyến số $0$ chia quả đất thành hai bán cầu Đông và Tây. Châu nào trên quả đất nằm ở cả Bắc bán cầu và Nam bán cầu, cả Đông bán cầu và Tây bán cầu?

— **VKT**

---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Lời giải đã hoàn hảo chưa?

Lời giải của bài toán chưa hoàn hảo ở chỗ: không hề đề cập gì đến điều kiện của bài toán $x \in (-\pi, \pi)$. Đúng ra chúng ta phải tìm $y$ để PT $y = f(x)$ (ẩn $x$) có nghiệm $x \in (-\pi, \pi)$.

**Lời giải đúng:** Đặt $t = \tan\dfrac{x}{2}$ ($-\infty < t < +\infty$), hàm $y = \dfrac{\cos x + 2\sin x + 3}{2\cos x - \sin x + 4}$ trở thành hàm:
$$g(t) = \frac{t^2 + 2t + 2}{t^2 - t + 3} \qquad (1)$$
GTLN, GTNN của hàm $y$ trên $(-\pi, \pi)$ chính là GTLN, GTNN của hàm $g(t)$ trên $\mathbb{R}$. Để tìm GTLN, GTNN của $g(t)$ trên $\mathbb{R}$, ta chuyển về việc tìm miền giá trị của $g$ (coi là tham số) để PT sau (ẩn $t$) có nghiệm:
$$(g - 1)t^2 - (g - 2)t + (3g - 2) = 0 \qquad (2)$$
- Nếu $g = 1$ thì $t = \dfrac{1}{3} \in \mathbb{R}$.
- Nếu $g \ne 1$ thì PT bậc hai $(2)$ có nghiệm khi và chỉ khi:
$$\Delta_t \ge 0 \iff (g - 2)^2 - 4(g - 1)(3g - 2) \ge 0 \iff \frac{2}{11} \le g \le 2.$$
Tóm lại PT $(2)$ có nghiệm $\iff \dfrac{2}{11} \le g \le 2$. Vậy $\max_{x \in (-\pi, \pi)} y = 2$, $\min_{x \in (-\pi, \pi)} y = \dfrac{2}{11}$.

*(Các bạn có lời giải đáp đúng kì này: Hoàng Văn Chương, Lê Hoàng Nguyên, Nguyễn Hòa, Hồ Văn Hòa, Nguyễn Lê Nguyên Phương).* — **Ngọc Hiển**

## Giải thế nào?

Trong cuốn *"Giới thiệu đề thi tuyển sinh năm 2000–2001"* có bài toán hình học không gian (câu Vb của trường ĐHSP Tp. Hồ Chí Minh, khối A, B):

*Cho hình chóp tứ giác đều $SABCD$, cạnh đáy bằng $a$, mặt bên tạo với đáy một góc $60^\circ$. Một mặt phẳng $(P)$ qua $AB$ tạo với $\text{mp}(ABCD)$ một góc $30^\circ$ cắt $SC, SD$ lần lượt tại $M$ và $N$. Tứ giác $ABMN$ là hình gì? Tính diện tích tứ giác $ABMN$ theo $a$?*

**Lời giải như sau:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/figures/fig-sai-lam-chop.svg' | relative_url }}" alt="Hình chóp tứ giác đều SABCD">
</figure>

Gọi $O$ là giao điểm của $AC$ và $BD$; $Q, E$ lần lượt là trung điểm của $AB, CD$. Khi đó $\widehat{SQE} = 60^\circ$. Trong $\triangle SQE$ kẻ phân giác trong của $\widehat{SQE}$ cắt $SE$ tại $R \implies \widehat{RQE} = 30^\circ$. Vậy $\text{mp}(P) \equiv \text{mp}(RAB)$. Do $AB \parallel CD$ nên $MN \parallel CD$. Dễ thấy $AN = BM \implies$ Tứ giác $ABMN$ là hình thang cân và:
$$S_{ABMN} = \frac{S_{ABCD}}{\cos\widehat{RQE}} = \frac{a^2}{\cos 30^\circ} = 2a^2.$$

Nếu gặp phải bài toán này khi đi thi đại học, bạn có giải như thế không? Vì sao?

— **Trần Văn Tân** *(Xóm 3, Hiệp Thượng, Hiệp Sơn, Kinh Môn, Hải Dương)*
