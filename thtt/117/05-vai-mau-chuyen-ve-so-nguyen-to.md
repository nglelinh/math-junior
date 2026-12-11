---
layout: thtt_article
title: "Vài mẩu chuyện về số nguyên tố"
slug: "05-vai-mau-chuyen-ve-so-nguyen-to"
section: "Đọc thêm"
author: "Vũ Ngọc Quỳnh"
issue: 117
month: "1–2"
year: 1981
magazine_pages: "15–16"
lang: vi
permalink: /thtt/117/05-vai-mau-chuyen-ve-so-nguyen-to/
---

Trong tập hợp các số nguyên dương, các số nguyên tố là các số chỉ chia hết cho số 1 và cho bản thân nó. Như vậy chỉ có một số nguyên tố chẵn, là số 2. Tính đến 100, ta có 25 số nguyên tố: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89 và 97 *(bản gốc in thêm số 1 ở đầu dãy theo quy ước cũ)*.

Các số nguyên tố là vô tận. Vào thế kỷ thứ 3 trước công nguyên, Ơ-cơ-lít đã chứng minh điều này bằng cách: cho $p$ là một số nguyên tố bất kỳ thì bao giờ cũng tìm được số nguyên tố lớn hơn $p$. Thật vậy: Đặt $P$ là tích tất cả các số nguyên tố cho đến $p$:

$$P = 1 \times 2 \times 3 \times 5 \times 7 \times 11 \times \dots \times p.$$

Thì $P + 1$ không chia hết cho tất cả các số trong tích trên, do đó hoặc chính $P + 1$ là số nguyên tố lớn hơn $p$, hoặc phải có số nguyên tố lớn hơn $p$ là ước của $P + 1$.

Rất nhiều nhà toán học — chuyên nghiệp hoặc nghiệp dư — đã nghiên cứu phương pháp nhanh để tính ra các số nguyên tố. Dĩ nhiên có một cách đơn giản để tìm ra tất cả các số nguyên tố trong khoảng từ 1 đến $N$. Đó là cách sàng của Ơ-ra-tô-ten (thế kỷ 3 trước công nguyên): viết tất cả các số nguyên liên tục từ 1 đến $N$, rồi xóa bỏ hết các bội số của các số nguyên tố từ 1 đến $\sqrt{N}$. Các số còn lại là các số nguyên tố.

Nhưng nếu có một tiêu chuẩn nào đó, đưa áp dụng vào một số bất kỳ mà cho biết ngay được số đó phải là số nguyên tố hay không, thì thật tiện lợi. Về vấn đề này, có thể nêu lên hai cách nghiệm, nhưng áp dụng trong thực tế rất hạn chế: cách nghiệm của người Anh Uyn-sơn và cách nghiệm của người Pháp Fec-ma.

Theo cách nghiệm của Uyn-sơn (1770) được La-grăng xác nhận năm 1773 *(bản gốc in nhầm 1973)* thì: $N$ là số nguyên tố nếu và chỉ nếu $(N - 1)! + 1$ chia hết cho $N$.

Ví dụ: $(7 - 1)! + 1 = 6! + 1 = 720 + 1 = 721$; $721$ chia hết cho 7. Vậy 7 là số nguyên tố. Trái lại $(9 - 1)! + 1 = 40321$, mà $40321$ không chia hết cho 9. Cho nên 9 không phải là số nguyên tố.

Trong thực tế, khi $N$ là nhỏ, dùng cách nghiệm trên là rất tốt quá rồi. Với $N$ càng lớn thì tính $(N - 1)!$ còn lâu hơn là chia $N$ cho các số nguyên tố $\le \sqrt{N}$.

Fec-ma, một nhà toán học nghiệp dư lỗi lạc người Pháp, năm 1640 đã phát hiện ra rằng (và điều này được Ơ-le chứng minh một cách chặt chẽ năm 1736):

> Nếu $p$ là số nguyên tố mà $a$ không chia hết cho $p$, thì $a^{p-1} - 1$ sẽ chia hết cho $p$.

Ví dụ, với $p$ là 5, $a$ là 3; 5 là số nguyên tố và 3 không chia hết cho 5. Vậy $3^{5-1} - 1 = 3^4 - 1 = 81 - 1 = 80$; 80 chia hết cho 5.

Nếu định lý đảo mà đúng, thì đây sẽ là một cách nghiệm thuận lợi. Định lý đảo, lấy $a = 2$, là: Nếu $2^{N-1} - 1$ chia hết cho $N$ thì $N$ sẽ là số nguyên tố! Ta thử lấy $N = 341$. Ta tính được ra, (tuy không phải dễ dàng, nhanh chóng) là $2^{340} - 1$ chia hết cho 341. Nhưng 341 không phải là số nguyên tố, vì $341 = 11 \times 31$. Định lý đảo không đúng.

Rồi các nhà toán học vẫn tính và thử. Vào năm 1901, người Mỹ D. N. Lê-me đã lập một bảng bao gồm tất cả các số từ 1 đến 10.000.000 kèm theo mọi ước số của các số đó. Trong 10 triệu số như vậy, có 664.580 số nguyên tố *(thực tế là 664.579 nếu không tính số 1)*.

Đến năm 1936, Hộp-pơ-nô và Crai-sit lại đưa ra ước số nhỏ nhất của tất cả các số từ $10^{12} - 10^4$ đến $10^{12} + 10^4$ (tức là từ 999 999 990 000 đến 1 000 000 010 000).

Có tất cả 50 847 479 số nguyên tố trong phạm vi các số từ số 1 đến số $10^9$.

Lại nói tiếp về số nguyên tố và số hoàn chỉnh. Nếu một số bằng với tổng các ước số (thực sự) của nó, thì đó là số hoàn chỉnh. Chẳng hạn số 6, số 28 là các số hoàn chỉnh:

$$6 = 1 + 2 + 3; \qquad 28 = 1 + 2 + 4 + 7 + 14.$$

Ơ-cơ-lít đã phát biểu: Những số có dạng $(2^p - 1)2^{p-1}$ mà $2^p - 1$ là số nguyên tố thì đó là những số hoàn chỉnh:

- $p = 2$ ta có số hoàn chỉnh $6$;
- $p = 3$ ta có số hoàn chỉnh $28$;
- $p = 5$ ta có số hoàn chỉnh $496$;
- $p = 7$ ta có số hoàn chỉnh $8128$.

Với $p = 11$, thì $2^{11} - 1 = 2047 = 23 \times 89$, không phải là số nguyên tố.

Vào thế kỷ 17, cha cố Mec-xen, với các lý lẽ rất phức tạp, đã dự đoán là $2^p - 1$ chỉ là số nguyên tố khi các trị của $p$ (và $p < 258$) là: 2, 3, 5, 7, 13, 17, 19, 31, 67, 127 và 257.

Cho đến nay, vẫn chưa rõ là có số hoàn chỉnh lẻ hay không. Tất cả các số hoàn chỉnh chẵn, đều tận cùng bởi 6 hoặc 28 và trừ số 6, nếu đem chia cho 9, đều có dư 1.

Cho đến năm 1922, đã phát hiện 5 chỗ sai trong dự đoán Mec-xen:

- Năm 1883, Péc-vuy-gianh phát hiện số $2^{61} - 1$ là số nguyên tố.
- Năm 1903, Côn tính ra: $2^{67} - 1 = 193\,707\,721 \times 761\,838\,257\,287$ không phải là số nguyên tố. (Có thể có sai lầm về ấn loát trong tài liệu Mec-xen, giữa 61 và 67 chăng!).
- Năm 1911, theo Pao-ơ thì $2^{89} - 1$ là số nguyên tố.
- Năm 1914, vẫn theo Pao-ơ: $2^{107} - 1$ là số nguyên tố.
- Năm 1922, Crai-sit: $2^{257} - 1$ không phải là số nguyên tố.

Từ khi có dự đoán Mec-xen, thì các số nguyên tố có dạng $2^p - 1$ được gọi là số Mec-xen. Nếu gọi $M_p$ là số Mec-xen liên quan với $p$ ($M_p = 2^p - 1$), thì cho đến trước năm 1750, đã biết được các số Mec-xen sau đây:

$$M_2,\, M_3,\, M_5,\, M_7,\, M_{13},\, M_{17},\, M_{19}.$$

Năm 1750, Ơ-le đã tìm ra $M_{31}$: $M_{31} = 2^{31} - 1 = 2.147.483.647$ *(bản gốc in nhầm chữ số cuối là 9)*.

Năm 1952, D. H. Lê-me và R. M. Rô-bin-xơn tìm ra $M_{521}$. Cùng năm đó, họ lại tìm ra $M_{607}$. Lại riêng D. H. Lê-me tìm ra các số nguyên tố $M_{1279}$, $M_{2203}$ và $M_{2281}$.

Năm 1958, A. An-đec-xơn và W. Ri-xen tìm ra $M_{3217}$.

Năm 1962, A. Hu-uây tìm ra $M_{4253}$ và $M_{4423}$.

Năm 1964, D. B. Gin-lê phát hiện $M_{9689}$, $M_{9941}$ và $M_{11213}$.

Đến năm 1971, Túc-kec-man làm thí nghiệm với các trị của $p$ cho đến 21000, phát hiện ra số nguyên tố $M_{19937}$. Số nguyên tố này gồm 6002 con số.

Vừa qua (1978) được sự giúp đỡ của D. H. Lê-me và của Túc-kec-man, Ních-ken và Nôn (hai học sinh Mỹ) đã đặt, chọn chương trình và chạy đến 350 giờ máy tính và tìm ra số Mec-xen thứ 25: $M_{21701} = 2^{21701} - 1$ với 6533 chữ số. Đó là số lớn nhất trong các số nguyên tố đã biết.

*VŨ NGỌC QUỲNH*
*(Theo tạp chí «Khoa học và đời sống» của Pháp số tháng 3 năm 1979)*

## Bảng kê các số Mec-xen đã được biết

| Thứ tự | Trị của $p$ | Trị của $M_p$ | Số chữ số | Người phát hiện | Năm phát hiện |
|---:|---:|---:|---:|---|---:|
| 1 | 2 | 3 | 1 | | Thời cổ đại |
| 2 | 3 | 7 | 1 | | Thời cổ đại |
| 3 | 5 | 31 | 2 | | Thời cổ đại |
| 4 | 7 | 127 | 3 | | Thời cổ đại |
| 5 | 13 | 8191 | 4 | Mersenne | 1644 |
| 6 | 17 | 131071 | 6 | Mersenne | 1644 |
| 7 | 19 | 524287 | 6 | Mersenne | 1644 |
| 8 | 31 | 2147483647 | 10 | Euler | 1750 |
| 9 | 61 | | 19 | Pervusin | 1883 |
| 10 | 89 | | 27 | Powers | 1911 |
| 11 | 107 | | 33 | Powers | 1914 |
| 12 | 127 | | 39 | Lucas | 1877 |
| 13 | 521 | | 157 | Lehmer, Robinson | 1952 |
| 14 | 607 | | 182 | Lehmer, Robinson | 1952 |
| 15 | 1279 | | 386 | Lehmer | 1954 |
| 16 | 2203 | | 663 | Lehmer | 1954 |
| 17 | 2281 | | 687 | Lehmer | 1954 |
| 18 | 3217 | | 969 | Riesel, Anderson | 1958 |
| 19 | 4253 | | 1281 | Hurwitz | 1962 |
| 20 | 4423 | | 1332 | Hurwitz | 1962 |
| 21 | 9689 | | 2917 | Gillies | 1964 |
| 22 | 9941 | | 2993 | Gillies | 1964 |
| 23 | 11213 | | 3376 | Gillies | 1964 |
| 24 | 19937 | | 6002 | Tuckerman | 1971 |
| 25 | 21701 | | 6533 | Nickel, Noll | 1978 |

*(Ghi chú: trong bản in gốc, $M_{13} = 8191$ bị in nhầm thành $8197$ và $M_{31} = 2147483647$ bị in nhầm thành $2147483649$; bảng trên đã hiệu đính chính xác giá trị toán học).*
