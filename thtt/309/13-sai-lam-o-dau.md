---
layout: thtt_article
title: "Sai lầm ở đâu?: Kết quả «Tìm tiếp tuyến» & Một lời giải lạ lùng!"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển & Nguyễn Văn Thiêm"
issue: 309
month: "03"
year: 2003
magazine_pages: "21 & 23"
pages: "21 & 23"
lang: vi
permalink: /thtt/309/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/309/photos/banner-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Kết quả: Tìm tiếp tuyến

Các bạn đã bình luận rất đúng: thí sinh đó không phân biệt được tiếp tuyến **đi qua** một điểm với tiếp tuyến **tại** một điểm.

Ta thấy $y = 0$ chỉ là phương trình tiếp tuyến với $(C)$ **tại** gốc tọa độ mà thôi. Mà như các bạn đã biết đề bài yêu cầu lập phương trình tiếp tuyến với $(C)$ **đi qua** $O(0, 0)$. Chỉ vì hiểu đầu bài không đúng mà thí sinh nọ đã bỏ sót mất hai tiếp tuyến. Vậy là nhầm một từ mà ... sai cả bài phải không các bạn?

**Lời giải đúng.** Phương trình đường thẳng $(\Delta)$ qua $O$ có hệ số góc $k$ là $y = kx$. $(\Delta)$ tiếp xúc với $(C) \iff$ hệ phương trình sau có nghiệm:
$$\begin{cases} \dfrac{1}{2}x^4 - \dfrac{1}{2}x^2 = kx & (1) \\ 2x^3 - x = k & (2) \end{cases}$$

Giải ra ta được $x = 0$, $x = -\dfrac{\sqrt{3}}{3}$, $x = \dfrac{\sqrt{3}}{3}$. Vậy có $3$ tiếp tuyến thỏa mãn điều kiện bài toán:
$$(\Delta_1): y = 0; \qquad (\Delta_2): y = -\frac{\sqrt{3}}{9}x; \qquad (\Delta_3): y = \frac{\sqrt{3}}{9}x.$$

**Nhận xét:**
1) Lưu ý rằng một điểm $M$ cho trước nằm trên đồ thị hàm số $y = f(x)$ (lưu ý các hàm bậc 3, bậc 4, hàm phân thức). Vì vậy có thể tồn tại nhiều tiếp tuyến **đi qua** $M$, ngoài tiếp tuyến với đồ thị tại chính điểm đó.
2) Các bạn có lời phân tích sai lầm tốt, gửi bài sớm về Tòa soạn: Đặng Thùy Trang (Hà Tây), Lê Hồng Nhung (Hòa Bình), Trần Thị Hoa My (Nam Định), Nguyễn Ngọc Sơn (Phú Yên), Trần Vinh Sơn (Đồng Tháp).

*Ngọc Hiển*

## Một lời giải lạ lùng!

Khi giải các bài toán bằng cách lập phương trình, đôi khi gặp những lời giải lạ lùng làm cho không ít người lúng túng! Ví dụ có bài toán: *Tìm một số gồm hai chữ số có các tính chất: Chữ số hàng chục nhỏ hơn chữ số hàng đơn vị là $4$, nếu đảo ngược thứ tự các chữ số của số đó thì số mới tạo thành lớn hơn số ban đầu là $27$.*

**Lời giải.** Gọi $x$ là chữ số hàng chục, $y$ là chữ số hàng đơn vị. Ta lập được hệ phương trình:
$$\begin{cases} x = y - 4 & (1) \\ (10y + x) - (10x + y) = 27 & (2) \end{cases}$$

Từ $(1), (2)$ có $10y + (y - 4) - [10(y - 4) + y] = 27$. Sau khi rút gọn ta được $4 = 3$ (!).

Vì sao lại như thế nhỉ?

*Nguyễn Văn Thiêm (Hà Nội)*
