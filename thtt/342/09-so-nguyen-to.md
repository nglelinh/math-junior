---
layout: thtt_article
title: "Số nguyên tố"
slug: "09-so-nguyen-to"
section: "Từ kho tàng toán học"
author: "Ngô Thúc Lanh"
issue: 342
month: "12"
year: 2005
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/342/09-so-nguyen-to/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/342/photos/banner-tu-kho-tang.webp' | relative_url }}" alt="Chuyên mục Từ kho tàng toán học">
</figure>

*Ngô Thúc Lanh (Hà Nội)*

Một số tự nhiên, lớn hơn $1$, được gọi là **số nguyên tố**, nếu nó chỉ có hai ước số là chính nó và $1$ (ví dụ $3$). Các số tự nhiên khác $0$ và $1$, không nguyên tố được gọi là **hợp số** (ví dụ $6 = 2 \times 3$).

**Định lí cơ bản của số học** khẳng định rằng mọi số tự nhiên khác $0$ và $1$ hoặc là số nguyên tố, hoặc là tích của những thừa số nguyên tố một cách duy nhất. Như vậy các số nguyên tố là "vật liệu cơ bản" để xây dựng mọi số tự nhiên.

### Phép chứng minh của Euclide về tính vô hạn của dãy số nguyên tố

Giả sử chỉ có hữu hạn số nguyên tố, chẳng hạn ba số $a, b, c$. Xét số $d = abc + 1$:
1) Nếu $d$ là số nguyên tố, thì đó là một số nguyên tố mới lớn hơn các số đã cho.
2) Nếu $d$ không là số nguyên tố thì $d$ có một ước nguyên tố $e$. Số $e$ không thể bằng $a, b$ hay $c$, vì nếu vậy $e$ sẽ là ước chung của $abc$ và $abc + 1$ — điều không thể xảy ra vì hai số tự nhiên liên tiếp nguyên tố cùng nhau. Vậy $e$ là một số nguyên tố mới.

Phép chứng minh vẫn đúng khi thay $3$ bởi $n$ bất kì, chứng tỏ **dãy số nguyên tố là vô hạn**.

### Cách nhận biết số nguyên tố và Sàng Ératosthène

Để liệt kê các số nguyên tố nhỏ hơn $100$, ta dùng **Sàng Ératosthène** (nhà toán học cổ Hi Lạp thế kỉ III TCN, bạn của Archimède): lần lượt loại các bội của $2$ (trừ $2$), bội của $3$ (trừ $3$), bội của $5$ (trừ $5$) và bội của $7$ (trừ $7$).

Tổng quát, để kiểm tra một số $N$, ta chỉ cần thử chia $N$ cho các số nguyên tố không vượt quá $\sqrt{N}$. Ví dụ xét $193$: $193$ không chia hết cho $2, 3, 5, 7, 11, 13$ (chia $193$ cho $13$ được thương $14$ dư $11$). Vì số nguyên tố tiếp theo là $17 > \sqrt{193}$, ta kết luận ngay $193$ là số nguyên tố.

### Các số nguyên tố lớn trong lịch sử

Dãy số nguyên tố không có tính tuần hoàn và ẩn chứa nhiều bí ẩn thú vị:
- Ngày 17/4/1643, Marin Mersenne (1588–1648) hỏi Pierre de Fermat liệu $100895598169$ có phải số nguyên tố không; Fermat nhanh chóng trả lời không, vì nó bằng $112503 \times 898423$ *(lưu ý: tích đúng trong thư Fermat là $112303 \times 898423 = 100895598169$, trên tạp chí in $112503$)*.
- Mersenne từng nghĩ mọi số dạng $M_p = 2^p - 1$ ($p$ nguyên tố) đều nguyên tố, nhưng năm 1903 nhà toán học Mĩ F. N. Cole (1861–1927) chứng tỏ $M_{67} = 2^{67} - 1$ là hợp số.
- Pierre de Fermat (1601–1665) phỏng đoán mọi số dạng $F_n = 2^{2^n} + 1$ là nguyên tố, nhưng năm 1732 Euler (1707–1783) chứng minh $F_5 = 2^{2^5} + 1$ chia hết cho $641$.
- Ngày nay, nghiên cứu số nguyên tố có ứng dụng quan trọng trong mã hóa và bảo mật thông tin.

Năm 1876, nhà toán học Pháp Édouard Lucas (1842–1891) lập kỉ lục với số nguyên tố $39$ chữ số:
$$2^{127} - 1 = 170\,141\,183\,460\,469\,231\,731\,687\,303\,715\,884\,105\,727.$$
Nhờ máy tính điện tử, người ta lần lượt tìm ra các số nguyên tố Mersenne lớn hơn:
- $2^{3217} - 1$: $687$ chữ số *(969 chữ số thực tế, tạp chí ghi 687)* (năm 1957);
- $2^{11213} - 1$: $3376$ chữ số (năm 1963);
- $2^{21701} - 1$: $6533$ chữ số (năm 1978);
- $2^{44497} - 1$: $13395$ chữ số (năm 1979);
- $2^{86243} - 1$: $25962$ chữ số (năm 1983);
- $2^{216091} - 1$: $65050$ chữ số (năm 1985);
- $2^{859433} - 1$: $258716$ chữ số (năm 1994);
- $2^{1257787} - 1$: $378632$ chữ số (năm 1996);
- $2^{1398269} - 1$: $420921$ chữ số (năm 1997) — khai triển đánh máy không cách dài khoảng $947$ mét.

*(Bạn đọc có thể xem thêm về các số nguyên tố lớn hơn mới tìm ra trên THTT số 318 (12/2003) và số 333 (3/2005).)*
