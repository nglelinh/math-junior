---
layout: thtt_article
title: "Giải trí toán học: Giải đáp «Tính góc» — Mã số bí mật"
slug: "13-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Hồng Quang, Phan Thanh Quang"
issue: 308
month: "02"
year: 2003
magazine_pages: "23"
pages: "23"
lang: vi
permalink: /thtt/308/13-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/photos/banner-giai-tri-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp bài: Tính góc

*(Theo bạn Đỗ Hoàng Huy, 11T1, THPT chuyên Lương Văn Tụy, Ninh Bình).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/figures/giai-tri-tinh-goc.svg' | relative_url }}" alt="Hình vẽ Giải đáp bài Tính góc">
  <figcaption>Hình vẽ bài toán Tính góc (tấm bìa tròn bán kính $R$ và hình nón tạo thành)</figcaption>
</figure>

Gọi $R = OA = OB$ là bán kính tấm bìa; $\widehat{AOB} = \alpha$ ($\alpha$ đo bằng radian, $0 < \alpha < 2\pi$). Độ dài cung $\widehat{AmB}$ còn lại sau khi cắt là $R(2\pi - \alpha) \quad (1)$. Sau khi dán ta được một hình nón có đáy là hình tròn bán kính $x$, chiều cao $h$, độ dài đường sinh là $R$. Từ $(1)$ suy ra $2\pi x = R(2\pi - \alpha) \quad (2)$. Gọi $V$ là thể tích của hình nón thì:
$$V = \frac{1}{3}\pi x^2 h = \frac{1}{3}\pi x^2\sqrt{R^2 - x^2} = \frac{2\pi}{3}\sqrt{\frac{x^2}{2} \cdot \frac{x^2}{2}(R^2 - x^2)} \le \frac{2\pi\sqrt{3}}{27}R^3$$
*(Áp dụng BĐT Côsi cho ba số dương $\dfrac{x^2}{2}, \dfrac{x^2}{2}, R^2 - x^2$).*

Đẳng thức xảy ra $\iff x = \dfrac{\sqrt{6}}{3}R \iff \alpha = \left(\dfrac{6 - 2\sqrt{6}}{3}\right)\pi \text{ (rad)}$ (theo $(2)$).

Vậy sản phẩm có thể tích lớn nhất khi góc ở tâm bằng $\left(\dfrac{6 - 2\sqrt{6}}{3}\right)\pi \text{ (rad)} \approx 66^\circ 3' 36''$.

*Nhận xét (Hồng Quang):* Ngoài bạn Huy có các bạn có lời giải gọn không cần dùng đạo hàm: Ngô Trí Nam (Hà Nội), Lê Quốc Đô (Nghệ An), Trần Đình Việt (Hà Tây), Dương Quỳnh Phương (Tp. Hồ Chí Minh).

## Mã số bí mật

Một chiến sĩ tình báo phải nhớ một mã số bí mật, khi truyền tin mới ghi ra. Con số đó gồm 20 chữ số mà nếu thêm chữ số 1 vào đầu bên trái và chữ số 9 vào đuôi của số đó, thì số mới bằng 99 lần số ban đầu. Bạn có thể đoán được con số bí mật đó không?

*Phan Thanh Quang (Tp. Hồ Chí Minh)*
