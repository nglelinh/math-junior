---
layout: thtt_article
title: "Câu lạc bộ: Lịch sử phát minh sáng chế — Giải đáp «Công trình của ai» — Sai lầm ở đâu?"
slug: "10-cau-lac-bo"
section: "Câu lạc bộ"
author: "Hà Anh — Hoài Thương — Ngọc Hiển — Trương Văn Tứ"
issue: 301
month: "07"
year: 2002
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/301/10-cau-lac-bo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/photos/banner-clb.webp' | relative_url }}" alt="Câu lạc bộ">
</figure>

## Cuộc chơi 2002: Ai biết nhiều hơn? — Lịch sử phát minh sáng chế

Kể từ khi có mặt trên trái đất con người không ngừng phát minh, sáng chế những dụng cụ, thiết bị phục vụ đời sống, sản xuất. Bạn hãy cho biết năm ra đời của một số thiết bị văn phòng, nhà phát minh, quê hương của nhà phát minh đó bằng cách điều chỉnh lại bảng thống kê chưa đúng dưới đây nhé!

| Thiết bị | Năm ra đời | Nhà phát minh | Quê hương |
| --- | --- | --- | --- |
| Bút chì | 1884 | L. E. Waterman (Oa-tơ-man) | Pháp |
| Bút máy | 1867 | L. Biró (Bi-rô) | Mỹ |
| Bút bi | 1642 | Pascal Blaise (Pat-xcan) | Mỹ |
| Máy tính quay tay | 1794 | C. L. Sholes (Sâu-lơ) | Pháp |
| Máy chữ | 1939 | N. J. Conté (Công-tê) | Hung-ga-ri |

*(Hà Anh)*

## Giải đáp: Công trình của ai

Công trình thứ nhất của Al Kachi (có tài liệu ghi mất năm 1429) sinh ở Ka-san nay thuộc Iran (Vương quốc Ba Tư cũ), làm việc ở Sa-ma-can (nay thuộc U-dơ-bê-ki-xtan). Công trình thứ hai của Brahmagupta sinh ra ở Multan (Ấn Độ cũ) nay thuộc Pa-ki-xtan. Dưới đây là bảng thống kê đúng:

| Công trình | Tên tác giả | Quê hương | Năm sinh, mất |
| --- | --- | --- | --- |
| Trong một tam giác $ABC$ có các cạnh là $a, b, c$ thì $a^2 = b^2 + c^2 - 2bc\cos A$ | An Ka-si (Al Kachi) | Ba Tư | ?–1430 |
| Diện tích một tứ giác lồi nội tiếp có các cạnh $a, b, c, d$ và nửa chu vi $p$ bằng $\sqrt{(p - a)(p - b)(p - c)(p - d)}$ | Bra-ma-gup-ta (Brahmagupta) | Ấn Độ | 598–660 |
| Nếu $A, B, C, D$ là bốn điểm thẳng hàng thì $\overline{BC} \cdot \overline{AD}^2 + \overline{CA} \cdot \overline{BD}^2 + \overline{AB} \cdot \overline{CD}^2 + \overline{BC} \cdot \overline{CA} \cdot \overline{AB} = 0$ | Stiu-uốt M. (Stewart Mathew) | Xcốt-len | 1717–1785 |
| Các cặp cạnh đối (kéo dài) của một lục giác nội tiếp trong một elip cắt nhau tại ba điểm thẳng hàng | Pat-xcan B. (Pascal Blaise) | Pháp | 1623–1662 |

Các bạn được nhận tặng phẩm kì này: Lại Văn Thiết (Vĩnh Phúc), Nguyễn Trần Quỳnh Điệp (Bình Định), Trần Lâm Bảo (Khánh Hòa), Trần Thanh Giang (TP. Hồ Chí Minh). *(Hoài Thương)*

## Sai lầm ở đâu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

### Kết quả: Lời giải phải chăng là đúng?

Nhiều bạn chưa chỉ rõ chỗ sai trong lời giải. Một số bạn giải lại bài toán vẫn chưa chính xác. Từ $2 + 2(\cos x + \sin x) \ge 2 - 2\sqrt{2} = 2(1 - \sqrt{2})$ không suy ra được $|2 + 2(\cos x + \sin x)| \ge |2 - 2\sqrt{2}| = 2(\sqrt{2} - 1)$.

Sau đây là một lời giải đúng: Vì $f(x) = |1 + 2\cos x| + |1 + 2\sin x| \ge 0$ nên để tìm GTNN của hàm số $y = f(x)$ ta tìm GTNN của hàm
$$g(x) = [f(x)]^2 = 6 + 4(\sin x + \cos x) + |1 + 2(\cos x + \sin x) + 4\sin x \cos x|.$$
Đặt $t = \cos x + \sin x$ ($-\sqrt{2} \le t \le \sqrt{2}$). Khi đó ta lại xét GTNN của hàm $h(t) = 6 + 4t + 2|2t^2 + 2t - 1|$ trên $[-\sqrt{2}, \sqrt{2}]$. Lập bảng biến thiên của hàm $y = h(t)$ trên $[-\sqrt{2}, \sqrt{2}]$ ta có:
$$\min_{t \in [-\sqrt{2}, \sqrt{2}]} h(t) = \min\left\{h\left(-\frac{\sqrt{3} + 1}{2}\right),\; h\left(\frac{\sqrt{3} - 1}{2}\right)\right\} = (\sqrt{3} - 1)^2.$$
Do đó $\min_{x \in \mathbb{R}} f(x) = \sqrt{3} - 1$. Ta cũng thấy $\max_{x \in \mathbb{R}} f(x) = 2(\sqrt{2} + 1)$.

Những bạn được nhận tặng phẩm: Đỗ Việt Cường (Hà Nam), Nguyễn Văn Nam (Hưng Yên), Nguyễn Văn Thường (Bắc Ninh), Lê Văn Tài (Thanh Hóa), Lê Duy Thứ (Nghệ An). *(Ngọc Hiển)*

### Lời giải đã hoàn hảo chưa?

Trong một quyển sách *"Phương pháp giải toán khảo sát hàm số"* có bài toán: *"Tìm giá trị nhỏ nhất (GTNN) và giá trị lớn nhất (GTLN) của hàm số*
$$y = \frac{\cos x + 2\sin x + 3}{2\cos x - \sin x + 4} \qquad (1),\quad x \in (-\pi, \pi)\text{''}$$
với lời giải như sau:

Vì $2\cos x - \sin x + 4 > 0,\; \forall x$, nên từ (1) có:
$$(2 + y)\sin x + (1 - 2y)\cos x = 4y - 3. \qquad (2)$$
PT (2) ẩn $x$ có nghiệm $\iff (2 + y)^2 + (1 - 2y)^2 \ge (4y - 3)^2 \iff \dfrac{2}{11} \le y \le 2$. Vậy $y_{\max} = 2$ và $y_{\min} = \dfrac{2}{11}$.

Lời giải trên đã hoàn hảo chưa? Còn lời giải của bạn?
*(Trương Văn Tứ — Thôn Vân Căn, TT Sịa, Quảng Điền, Thừa Thiên Huế)*
