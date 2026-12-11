---
layout: thtt_article
title: "Sắp xếp các trang sách để in"
slug: "14-toan-hoc-muon-mau-sap-xep-cac-trang-sach-de-in"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 378
month: "12"
year: 2008
magazine_pages: "31"
pages: "31"
lang: vi
permalink: /thtt/378/14-toan-hoc-muon-mau-sap-xep-cac-trang-sach-de-in/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/photos/banner-thmm.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

Để in một quyển sách có $16(n + 1)$ trang ruột người ta thường xếp từng bộ $16$ trang in trên hai mặt của tờ giấy hình chữ nhật, trong đó số trang (từ $16k + 1, 16k + 2, \dots$ đến trang $16k + 16$ với $k$ thuộc tập hợp $\{0, 1, 2, \dots, n\}$) được ghi ở vị trí các hình bầu dục như ở hình 1 và hình 2. Khi gấp các tờ giấy đó một số lần ta được *một tay sách* gồm $16$ trang in, sau đấy khâu các *tay sách* theo thứ tự $k$ từ $0$ đến $n$ rồi cắt xén các mép phía ngoài gáy sách thì được ruột quyển sách. Dưới đây để tiện lập luận ta chỉ xét *một tay sách* từ trang $1$ đến trang $16$ (ứng với $k = 0$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/figures/fig-14-h1.svg' | relative_url }}" alt="Hình 1 — Mặt trên tờ giấy ABCD">
  <figcaption>Hình 1. Mặt trên</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/figures/fig-14-h2.svg' | relative_url }}" alt="Hình 2 — Mặt dưới tờ giấy ABCD">
  <figcaption>Hình 2. Mặt dưới</figcaption>
</figure>

Quá trình gấp tờ giấy hình chữ nhật $ABCD$ được thực hiện theo ba thao tác sau (xem hình 1):
1. Gấp đôi tờ giấy $ABCD$ theo đường thẳng $EF$ từ phải sang trái để $BC$ trùng với $AD$.
2. Gấp đôi tờ giấy $ADEF$ theo đường thẳng $GQ$ từ trên xuống dưới để $DE$ trùng với $AF$.
3. Gấp đôi tờ giấy $AGQF$ theo đường thẳng $HK$ từ trái sang phải để $AG$ trùng với $FQ$.

Sau lần gấp cuối cùng theo gáy $HK$ thì số trang nhìn thấy là trang $1$ và các trang tiếp theo được ghi theo thứ tự từ nhỏ đến lớn.

## Dành cho bạn đọc

1. Tìm mối liên hệ giữa các số trang của cùng một mặt tờ giấy, của hai mặt tờ giấy $ABCD$ (h. 1 và h. 2).
2. Từ đó hãy rút ra quy tắc điền số trang trên hai mặt của tờ giấy $ABCD$.
