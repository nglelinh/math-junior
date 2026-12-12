---
layout: thtt_article
title: "Khám phá mới về sự phân bố các số nguyên tố"
slug: "09-kham-pha-moi-ve-su-phan-bo-cac-so-nguyen-to"
section: "Từ kho tàng toán học"
author: "Nguyễn Văn Thiêm"
issue: 326
month: "08"
year: 2004
magazine_pages: "21, 9"
pages: "21, 9"
lang: vi
permalink: /thtt/326/09-kham-pha-moi-ve-su-phan-bo-cac-so-nguyen-to/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/photos/banner-kho-tang.webp' | relative_url }}" alt="Chuyên mục Từ kho tàng toán học">
</figure>

Từ nhiều thế kỉ, các nhà toán học tìm kiếm một công thức nêu lên sự phân bố các số nguyên tố trong dãy các số tự nhiên. Những kết quả mới đây có thể dẫn đến chìa khóa đúng của vấn đề.

Hai nhà toán học, Daniel A. Goldston, Trường Đại học Quốc gia San José ở California và Cem Y. Yildirim, Trường Đại học Bogazici ở Istanbul, vừa đạt được những tiến bộ kì diệu trong việc tìm hiểu sự phân bố những số nguyên tố. *"Khám phá mới này là lí thú nhất trong 30 năm gần đây về vấn đề đó. Tuy vậy, các chuyên gia vẫn kiểm tra tính xác thực của khám phá đó"* — nhà toán học Hugh L. Montgomery, Trường Đại học Michigan ở Ann Arbor đánh giá.

Trong dãy $n$ số nguyên liên tiếp $k + 1, k + 2, \dots, k + n$ với $k$ nhỏ thì có nhiều số nguyên tố, nhưng với $k$ khá lớn lại hiếm số nguyên tố. Đến số hàng tỉ thì cứ khoảng 20 số nguyên mới có một số nguyên tố.

Đến cuối thế kỉ 19, các nhà toán học đã tìm được sự phân bố các số nguyên tố theo một công thức gần đúng đơn giản lạ kì: khoảng cách trung bình giữa hai số nguyên tố liên tiếp $p_k, p_{k+1}$ với $p_k < x < p_{k+1}$ gần bằng lôgarit tự nhiên (cơ số $e = 2{,}71828\dots$) của $x$, nghĩa là $p_{k+1} - p_k \approx c \ln x$, với hằng số $c$ gần bằng $1$ (ví dụ, nếu $x = 60$ thì hai số nguyên tố gần kề nó nhất là $59$ và $61$. Khoảng cách của chúng là $2$, mà $\ln 60 \approx 4{,}09$). Nhưng có lúc, khoảng cách giữa những số nguyên tố lại bé hơn nhiều hoặc lớn hơn nhiều so với $\ln x$ (ví dụ khoảng cách giữa hai số nguyên tố $523$ và $541$ bằng $18$, nhưng lấy $x = 530$ thì $\ln 530 \approx 6{,}27$). Một trong những bài toán nổi tiếng của lí thuyết số là bài toán những số nguyên tố sánh đôi $p$ và $p + 2$ (như $17$ và $19$): giả thiết rằng tồn tại vô hạn những cặp số nguyên tố có hiệu số bằng $2$. Thế mà trong hơn một thế kỉ, các nhà toán học đã cố gắng chứng minh điều đó, nhưng uổng công. Tuy vậy, họ thành công trong những nghiên cứu rộng hơn về những số nguyên tố cách nhau một khoảng nhỏ hơn khoảng mà công thức tổng quát dự kiến. Năm 1965, Enrico Bombieri, ở Viện nghiên cứu cao cấp Princeton, New Jersey, và Harold Davenport, đã chứng minh rằng tồn tại vô hạn cặp số nguyên tố liên tiếp $p_k, p_{k+1}$ có một khoảng cách nhỏ hơn nửa khoảng cách trung bình $\ln x$ giữa hai số nguyên tố (ví dụ khoảng cách giữa $101$ và $103$ là $2$ thì $\ln 102 \approx 4{,}6$ và $103 - 101 < \dfrac{\ln 102}{2}$ nghĩa là $c < \dfrac{1}{2}$). Cuối những năm 80, sự ước lượng số $c$ chuyển từ một nửa đến một phần tư đối với các số nguyên tố khá lớn. Ngày nay, A. Goldston và Cem Y. Yildirim vừa có một khám phá còn quan trọng hơn nhiều: *cho một phân số $\dfrac{a}{b}$, dù nhỏ đến đâu cũng tồn tại vô hạn cặp số nguyên tố liên tiếp $p_k, p_{k+1}$ có một khoảng cách nhỏ hơn tích $\dfrac{a}{b}$ với khoảng cách trung bình của chúng tức là $\dfrac{a}{b}\ln x$ với $p_k < x < p_{k+1}$.*

*"Những kết quả này phá tan cả một chuỗi kỉ lục trước đó. Phần nào như thể một ai đó chạy 1000 mét hết hai phút"*, Carl Pomerance, phòng thí nghiệm Bell ở Murray Hill, New Jersey, nói.

Brian Conrey, phụ trách Viện Toán học Mỹ ở Palo Alto, California, cũng có ý kiến như vậy: *"Đó là một khám phá khác thường"*. Ý tưởng đổi mới của Goldston và Yildirim là không hạn chế ở sự phân bố các cặp số nguyên tố, mà còn nghiên cứu chúng theo những dãy ba, bốn hoặc hơn nữa. Mở rộng phạm vi nghiên cứu như vậy đã cho phép họ đơn giản hóa các công thức ước lượng khoảng cách giữa các số nguyên tố. Và họ hết sức ngạc nhiên là đã có được kết quả mới về những khoảng cách đó, nhỏ hơn nhiều khoảng cách trung bình. *"Kết quả này tốt hơn nhiều, đến nỗi tôi tưởng mình đã nhầm. Như mọi người, tôi cực kì ngạc nhiên thấy đạt được kết quả đó dễ dàng đến như vậy"*, A. Goldston, người đã làm việc từ 20 năm nay với vấn đề đó, nhớ lại.

Sự phân bố các số nguyên tố có liên hệ chặt chẽ với một trong những vấn đề nổi tiếng nhất về toán học *"Giả thuyết Riemann"*, liên quan đến một tổng vô hạn gọi là hàm dê-ta $\zeta(s) = \displaystyle\sum_{n=1}^\infty \frac{1}{n^s}$. Năm 2000, Viện toán học Clay ở Cambridge, Massachusetts, đã treo giải thưởng một triệu đôla cho người chứng minh được giả thuyết Riemann. Theo Daniel A. Goldston, kết quả mới nói trên sẽ cho phép cung cấp những lời giải thích rõ ràng hơn về hàm dê-ta.

*NGUYỄN VĂN THIÊM (Theo Courrier International 23-4-2003)*
