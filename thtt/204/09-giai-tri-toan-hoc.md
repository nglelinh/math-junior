---
layout: thtt_article
title: "Giải trí toán học: Giải đáp bài Đếm đèn — Thay chữ bằng số — Trao đổi về bài toán phương trình kiểu Fermat"
slug: "09-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Bình Phương, Nguyễn Đức Tấn, Trần Đỗ Hùng, Lê Sỹ Quang"
issue: 204
month: "6"
year: 1994
magazine_pages: "Bìa 4"
pages: "Bìa 4"
lang: vi
permalink: /thtt/204/09-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/204/photos/giai-tri-toan-hoc-banner.webp' | relative_url }}" alt="Giải trí toán học">
</figure>

## Giải đáp bài «Đếm đèn»

Gọi $x$ là số đèn treo đêm Trung thu. Theo đầu bài ta có $x \;\vdots\; 5$, $x$ chia $7$ dư $2$, $x$ chia $9$ dư $4$. Như vậy $x + 5 \;\vdots\; 5$, $x + 5 \;\vdots\; 7$ và $x + 5 \;\vdots\; 9$.

Nhưng $5$, $7$ và $9$ là các số nguyên tố cùng nhau nên $x + 5 \;\vdots\; 5 \times 7 \times 9$, hay $x + 5 = 315k$ ($k$ là số nguyên dương). Cũng theo đầu bài thì $300 < x < 400$. Vậy $x + 5 = 315$ ($k = 1$). Từ đó suy ra: $x = 310$.

*(Theo Lê Bích Thảo, 6A, Trường Quang Trung, Tây Sơn, Bình Định và một số bạn khác.)*

*BÌNH PHƯƠNG*

---

## Thay chữ bằng số

Thay dấu `*` và các chữ bằng các chữ số thích hợp để phép tính sau là đúng:

$$\begin{array}{r} \text{TOANHOC} \\ -\;\; \text{HOCTOAN} \\ \hline 8 * 23 * 81 \end{array}$$

*NGUYỄN ĐỨC TẤN*

---

## Trao đổi về bài toán phương trình kiểu Fermat

Bài toán tìm nghiệm nguyên dương của phương trình

$$x_1^n + x_2^n + \dots + x_n^n = \overline{x_1 x_2 \dots x_n} \qquad (x_1 \ne 0,\; n \ge 2) \qquad (1)$$

được giới thiệu hai lần trên báo *Toán học và Tuổi trẻ* (số 193/1993 và 201/1994) đã gây nhiều hứng thú cho học sinh chuyên Tin trường PTTH Công nghiệp Hà Đông chúng tôi.

Đây là một bài toán hay về mặt Tin học: chúng tôi đã phải vận dụng nhiều suy nghĩ mang tính chất «Tin học» (xử lí vấn đề tràn ô nhớ, hiệu suất về mặt thời gian có thể chấp nhận được: không lâu quá). Với số báo 201/1994 chúng tôi háo hức giải bài toán với lời thúc giục của tác giả Tạ Hồng Quảng: *«Ai sẽ là người tìm được nghiệm tiếp theo lớn hơn $912\,985\,153$?»*

Kết quả bước đầu chúng tôi đã tìm thấy các nghiệm lớn hơn số này là những số sau đây:

$$4\,679\,307\,774,\quad 32\,164\,049\,650,\quad 32\,164\,049\,651,\quad 40\,028\,394\,225,$$

$$42\,678\,290\,603,\quad 44\,708\,635\,679,\quad 49\,388\,550\,606,\quad 82\,693\,916\,578,\quad 94\,204\,591\,914.$$

### Thuật toán chính

- Tạo mảng dữ liệu chứa sẵn các kết quả tính toán nhiều lần.
- Quay lui không đệ qui để tạo các hoán vị của các chữ số.
- Đặt một số mắt lọc thích hợp (kiến thức Toán).

Với máy vi tính Fujikama 286 chương trình chạy trong thời gian $97\text{ s}$; với máy vi tính AcerMate 486 chương trình chạy trong thời gian $40\text{ s}$. Rất tiếc, đến đây chương trình của chúng tôi còn bị phụ thuộc vào chữ số tin cậy thứ $12$ (kiểu dữ liệu `Real` của máy tính) nên chúng tôi không thể đưa ra những kết quả khác nữa; nhưng chúng tôi nghĩ có thể thay đổi lại kiểu cấu trúc dữ liệu (chọn kiểu `String`) và hi vọng có thể khắc phục được tình trạng này. Phải chăng sẽ có sự may mắn đến với những người chịu khó tìm kết quả với những con số có số chữ số là $13$. Chúng tôi mong được trao đổi với các bạn trong thời gian tới.

### Các nghiệm của phương trình kiểu Fermat ($n = 3 \dots 11$)

| $n$ | Các nghiệm (số tự mãn / narcissistic numbers) |
| :-: | :--- |
| $3$ | $153,\; 370,\; 371,\; 407$ |
| $4$ | $1\,634,\; 8\,208,\; 9\,474$ |
| $5$ | $54\,748,\; 92\,727,\; 93\,084$ |
| $6$ | $548\,834$ |
| $7$ | $1\,741\,725,\; 4\,210\,818,\; 9\,800\,817,\; 9\,926\,315$ |
| $8$ | $24\,678\,050,\; 24\,678\,051,\; 88\,593\,477$ |
| $9$ | $146\,511\,208,\; 472\,335\,975,\; 534\,494\,836,\; 912\,985\,153$ |
| $10$ | $4\,679\,307\,774$ |
| $11$ | $32\,164\,049\,650,\; 32\,164\,049\,651,\; 40\,028\,394\,225,\; 42\,678\,290\,603,\; 44\,708\,635\,679,\; 49\,388\,550\,606,\; 82\,693\,916\,578,\; 94\,204\,591\,914$ |

*Ai sẽ là người tìm được nghiệm tiếp theo lớn hơn $94\,204\,591\,914$?*

*TRẦN ĐỖ HÙNG – LÊ SỸ QUANG*
