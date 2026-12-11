---
layout: thtt_article
title: "Tóm tắt lịch sử xuất hiện khái niệm tích phân"
issue: 342
order: 13
section: "Lịch sử toán học"
author: "Trần Lương Công Khanh"
magazine_pages: "28–30"
lang: vi
permalink: /thtt/342/13-tom-tat-lich-su-xuat-hien-khai-niem-tich-phan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/342/photos/banner-lich-su.webp' | relative_url }}" alt="Lịch sử toán học">
</figure>

*Trần Lương Công Khanh — Nghiên cứu sinh tại Trung tâm Leibniz, Đại học Joseph Fourier, Pháp*

## Từ phương pháp «vét cạn» cổ đại đến các phần tử vô cùng bé

Để xác định diện tích $A$ của một viên phân parabol, **Archimède** (khoảng 287–212 TCN) đã sử dụng phương pháp «vét cạn»: tăng dần số cạnh của đa giác nội tiếp sao cho hiệu $A - U$ giữa diện tích viên phân và diện tích đa giác nhỏ tùy ý, rồi dùng lập luận phản chứng để kết luận. Trong bài toán cầu phương$^{(1)}$ các hình phẳng, ông áp dụng cùng kiểu chứng minh cho từng trường hợp riêng mà chưa nhận ra bản chất thống nhất của lớp bài toán này.

Kế thừa phương pháp Archimède, **Thabit ibn Qurra** (836–901) đã giải bài toán cầu phương viên phân parabol — tương đương với tích phân hiện đại:
$$\int_0^a \sqrt{px}\,dx.$$
Tư tưởng cốt lõi ở giai đoạn sơ khai này là xấp xỉ diện tích cần tìm bằng tổng Darboux. Cuối thế kỉ X, **Ibn Al-Haytham** (965–1039) tính được thể tích khối paraboloic tròn xoay, trở thành người đầu tiên giải bài toán tương đương với:
$$\int_0^a x^4\,dx.$$

Năm 1586, khi tìm trọng tâm hình phẳng theo phương pháp Archimède, **Stevin** xét chuỗi vô hạn
$$1 + \frac{1}{4} + \frac{1}{16} + \dots$$
Khác với Archimède chỉ dừng ở số hạng thứ $n$ cộng thêm phần dư, Stevin đã nhìn chuỗi vô hạn theo nghĩa vô hạn «tiềm năng»$^{(2)}$. Tiếp đó, **Valerio** (1552–1618) cải biên và tổng quát hóa phương pháp «vét cạn» nhằm rút gọn các chứng minh rườm rà.

Bước sang thế kỉ XVII, **Kepler** (1571–1630) đồng nhất hình tròn với đa giác đều nội tiếp vô hạn cạnh và tính diện tích qua tổng diện tích các tam giác vô cùng bé có đỉnh ở tâm; tổng quát hơn, ông chia các mặt và vật thể thành vô hạn phần tử vô cùng bé cùng kích thước để tính thể tích vật thể tròn xoay. **Cavalieri** (1598–1647) hình dung đường là tập hợp các điểm như xâu chuỗi hạt ngọc, còn mặt là tập hợp các đường như tấm vải dệt từ nhiều sợi chỉ; để tránh cộng vô hạn phần tử, ông xác định tỉ số diện tích các mặt qua tỉ lệ các phần tử «không thể phân chia được». Trong khi các phần tử của Cavalieri có dạng phẳng, **Toricelli** (1608–1647) nghiên cứu các phần tử dạng hình trụ để hoàn thiện phương pháp này.

**Roberval** (1602–1675) phát triển tiếp phương pháp các phần tử «không thể phân chia được» bằng cách quay lại cách tiếp cận số học của Stevin và Valerio với các cấp số cộng vô hạn, cho rằng vô hạn đa giác sẽ phủ kín toàn thể hình phẳng cần xét. Từ năm 1636, **Fermat** (1601–1665) đã cầu phương được các parabol $y = ax^m$ ($m$ nguyên không âm) và xây dựng phương pháp tổng quát dùng cấp số nhân để cầu phương mọi parabol và hyperbol (trừ một trường hợp duy nhất). **Pascal** (1623–1662) đối chiếu góc nhìn hình học với số học, so sánh phần tử «không thể phân chia được» trong hình học với số $0$ trong số học và hoàn thiện công cụ giải tích tính diện tích. **Barrow** (1630–1677) là người đầu tiên thấy rõ mối liên hệ giữa bài toán tiếp tuyến và bài toán diện tích, dù ngôn ngữ hình học thời đó cản trở ông diễn đạt tường minh.

## Newton và Leibniz: Sự ra đời của phép tính vi tích phân

**Newton** (1642–1727) nghiên cứu các lượng vô cùng bé (*increment*), kí hiệu số gia diện tích là $oS$ và xét tỉ số biến thiên tức thời $\dfrac{oS}{o}$ tại hoành độ $x_0$, phát hiện tỉ số này bằng $f(x_0)$ — theo ngôn ngữ ngày nay là $S'(x_0) = f(x_0)$. Ông tính diện tích dưới đồ thị $y = f(x)$ bằng cách đảo ngược phép lấy đạo hàm, tức là tính *tích phân bất định* của $f$. Từ năm 1669, Newton đã chỉ rõ mối liên hệ giữa diện tích và đạo hàm, tuy chưa đưa ra định nghĩa tường minh cho đạo hàm, tích phân và số gia vô cùng bé.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/342/figures/lsth-newton-dien-tich.svg' | relative_url }}" alt="Số gia diện tích oS của Newton">
  <figcaption>Minh họa số gia diện tích $oS$ của Newton trên đoạn $[x_0, x_0 + o]$</figcaption>
</figure>

Trong luận án năm 1666, **Leibniz** (1646–1716) khảo sát dãy các số chính phương $0, 1, 4, 9, 16, 25, 36, \dots$ và lập dãy sai phân giữa hai số hạng liên tiếp $1, 3, 5, 7, 9, 11, \dots$, nhận thấy tổng $n$ số hạng đầu của dãy thứ hai đúng bằng số hạng thứ $n + 1$ của dãy thứ nhất:

| $x$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y = f(x) = x^2$ | $0$ | $1$ | $4$ | $9$ | $16$ | $25$ | $36$ |
| $l = f(x) - f(x - 1)$ | | $1$ | $3$ | $5$ | $7$ | $9$ | $11$ |
| $\text{omn}.\, l = y$ | | $1 = 1$ | $1 + 3 = 4$ | $1 + 3 + 5 = 9$ | $1 + 3 + 5 + 7 = 16$ | $1 + 3 + 5 + 7 + 9 = 25$ | $1 + 3 + 5 + 7 + 9 + 11 = 36$ |

Từ các ghi chép năm 1675, Leibniz hệ thống hóa ý tưởng này với phép tính các vô cùng bé: ông xem dãy thứ nhất như giá trị của một hàm số$^{(3)}$ và dãy thứ hai là hiệu hai giá trị kề nhau kí hiệu bằng $l$, dùng $\text{omn}$ (từ tiếng La tinh *omnia*) chỉ tổng các hiệu $l$, viết thành $\text{omn}.\, l = y$. Sau đó ông thay $l$ bằng $dy$ và thay $\text{omn}$ bằng dấu $\int$ (chữ $S$ cách điệu từ *summa*), thu được hệ thức $\int dy = y$. Khác với Newton dùng tích phân bất định qua tỉ số biến thiên, Leibniz dùng *tích phân xác định*$^{(4)}$ và xem diện tích, thể tích như tổng các phần tử vô cùng bé — tư tưởng vẫn được dùng trong tính toán tích phân trên máy tính ngày nay.

## Từ Euler, Cauchy đến lí thuyết tích phân hiện đại

**Euler** (1707–1783) là người đầu tiên áp dụng kĩ thuật lấy tích phân của Newton vào khai triển hàm thành chuỗi vô hạn rồi lấy tích phân từng số hạng khả tích của chuỗi.

**Cauchy** (1789–1857) lần đầu đưa ra định nghĩa chặt chẽ của tích phân vào năm 1823, dùng kí hiệu
$$\int_{x_0}^{X} f(x)\,dx$$
do Fourier đề xuất (một số tài liệu cho rằng Leibniz cũng đã dùng), đồng thời nhấn mạnh phải chứng minh sự tồn tại của tích phân trước khi khảo sát tính chất. Bằng cách đặt
$$F(x) = \int_{x_0}^{x} f(t)\,dt \qquad (x \in [x_0, X]),$$
Cauchy là người đầu tiên chứng minh định lí cơ bản của phép tính vi tích phân $F'(x) = f(x)$ với mọi $x \in [x_0, X]$ và xác lập mối liên hệ giữa tích phân với vi phân. Trong sách giáo khoa hiện nay, tích phân của $f(x)$ từ $a$ đến $b$ thường được tính theo công thức Newton–Leibniz:
$$\int_{a}^{b} f(x)\,dx = F(b) - F(a),$$
trong đó $F(x)$ là một nguyên hàm của $f(x)$.

Năm 1854, **Riemann** (1826–1866) trình bày luận văn *«Về việc khai triển các hàm số thành chuỗi lượng giác»*, xây dựng lí thuyết tích phân tổng quát hơn Cauchy nhằm khai triển chính xác các hàm có vô hạn điểm gián đoạn thành chuỗi Fourier. Theo **Chambadal**, lí thuyết tích phân hiện đại gồm hai mảng lớn — tích phân của các hàm số và độ đo các tập hợp — và hai mảng này được thống nhất nhờ lí thuyết tổng quát về độ đo do **Daniell** xây dựng.

## Chú thích

- $^{(1)}$ *Cầu phương* là phép tính một tích phân xác định hay xác định một diện tích, như diện tích miền giới hạn bởi một đường cong kín (đường tròn, elip...) hoặc diện tích một hình thang cong.
- $^{(2)}$ **Aristote** (384–322 TCN) phân biệt hai loại vô hạn: vô hạn thực tại và vô hạn tiềm năng.
- $^{(3)}$ Vào thời kì này, Leibniz chưa biết đến định nghĩa dãy số hiện đại: dãy số là một ánh xạ từ $\mathbb{N}$ vào $\mathbb{R}$, tức một hàm số có miền xác định là $\mathbb{N}$.
- $^{(4)}$ Cho đến năm 1690, Leibniz vẫn gọi là *phép tính tổng*; sau đó, theo lời khuyên của Jacques Bernoulli, ông ưa dùng thuật ngữ *phép tính tích phân* để chỉ cách tìm bằng việc dồn lại (*tích*) các bộ phận (*phân*).
