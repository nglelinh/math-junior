---
layout: thtt_article
title: "MAPLE và số nguyên tố"
slug: "12-maple-va-so-nguyen-to"
section: "Tin học"
author: "Phạm Huy Điển – Tạ Duy Phượng (Hà Nội)"
issue: 250
month: "04"
year: 1998
magazine_pages: "24, 20"
pages: "24, 20"
lang: vi
permalink: /thtt/250/12-maple-va-so-nguyen-to/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/photos/tin-hoc.webp' | relative_url }}" alt="Chuyên mục Tin học">
</figure>

Trong bài *"MAPLE với toán học phổ thông"* (Tạp chí THTT số 2 (248), 1998) chúng tôi đã giới thiệu với các bạn đôi nét về chương trình này. Trong bài viết này chúng tôi chỉ giới thiệu một trong những ứng dụng của MAPLE: **Kiểm tra một số giả thuyết về số nguyên tố.**

Ta biết rằng: bằng thuật toán Euclid có thể phân tích một số nguyên bất kì ra các thừa số nguyên tố, tức là viết được dưới dạng tích của các số nguyên tố. Tuy nhiên việc phân tích một số lớn ra thừa số nguyên tố (hoặc chứng tỏ nó là số nguyên tố) đòi hỏi khá nhiều thời gian, thậm chí là không thể thực hiện được nếu ta chỉ có bút và giấy, vì phải làm một số lớn phép tính chia. Với MAPLE, bạn chỉ cần một vài giây để làm việc đó bằng lệnh `ifactor`.

## Thí dụ 1
Để phân tích $2$ số `10000000000000000001` và `1000000000000000000001` bạn hãy vào chương trình Maple và dùng lệnh:

```maple
> ifactor(10000000000000000001);
                (11) (909090909090909091)
> ifactor(1000000000000000000001);
          (73) (137) (1676321) (5964848081)
```

*(dòng dưới là kết quả).*

Thí dụ này thú vị ở chỗ nó liên quan tới một câu hỏi được Giáo sư Lại Đức Thịnh nói đến trong báo THTT: *"Có bao nhiêu số nguyên tố dạng $10\dots 01$ với $n$ chữ số $0$?"* Và Giáo sư cũng cho biết rằng hiện chưa có câu trả lời. Với MAPLE, bạn chỉ mất vài phút để có thể khẳng định rằng tất cả các số dạng trên với $n$ từ $2$ đến $44$ đều là hợp số. Như vậy, trong $44$ số đầu dạng trên chỉ có duy nhất một số nguyên tố là $101$.

## Thí dụ 2
Ta hãy cùng nhau kiểm tra giả thuyết: $A_n = p_2 p_3 \dots p_n - 2$, trong đó $p_k$ là số nguyên tố thứ $k$ ($p_1 = 2,\; p_2 = 3,\; p_3 = 5, \dots$), là nguyên tố với mọi $n$. Giáo sư Lại Đức Thịnh viết rằng: *"Bằng cách thử, ta thấy rằng các số $A_3, A_4, A_5, A_6, A_7$ đều là số nguyên tố. Có lẽ thử với một vài giá trị nữa của $n$ ta sẽ tìm được một hợp số. Tuy nhiên muốn kiểm tra $A_8$ cần làm $300$ phép chia và kiểm tra $A_9$ cần $1300$ phép chia, tức là mất vài buổi làm tính"* (Tuyển tập 30 năm tạp chí THTT, Nxb Giáo dục, 1997, trang 343).

Với Maple ta sẽ kiểm chứng được ngay điều tiên đoán của Giáo sư L.Đ. Thịnh mà chẳng tốn công sức gì. Thật vậy:

```maple
> ifactor(3*5*7*11*13*17*19-2);
                    (4849843)
> ifactor(3*5*7*11*13*17*19*23-2);
                    (111546433)
> ifactor(3*5*7*11*13*17*19*23*29-2);
              (43) (167) (450473)
```

Như vậy $A_8, A_9$ vẫn là số nguyên tố, nhưng $A_{10}$ là hợp số. Hơn nữa, bạn hãy bỏ ra một vài phút để kiểm tra tiếp và sẽ thấy rằng trong $21$ số đầu tiên (có dạng nói trên) thì $A_3, A_4, A_5, A_6, A_7, A_8, A_9, A_{11}, A_{13}, A_{16}, A_{20}$ là các số nguyên tố, còn lại là hợp số.

## Thí dụ 3
Các số dạng $2^p - 1$, trong đó $p$ là số nguyên tố được gọi là **số Mersenne**. Người ta đã tìm thấy khá nhiều số nguyên tố Mersenne: $2^2 - 1;\; 2^3 - 1;\; 2^5 - 1;\; 2^7 - 1;\; 2^{13} - 1;\; 2^{17} - 1;\; 2^{19} - 1;\; 2^{31} - 1;\; 2^{61} - 1\dots$ Việc tìm ra số Mersenne được coi là rất khó trước đây. Các số Mersenne quan trọng ở chỗ nó liên quan mật thiết tới các vấn đề khác của số học như số hoàn chỉnh... Dùng MAPLE để thử với $p = 521, 607, 1279, 2203, 2281$ bạn sẽ được các số nguyên tố rất lớn, thí dụ $2^{2281} - 1$ là một số nguyên tố lớn với gần $700$ chữ số *(bản gốc in nhầm 7000 chữ số)*. Bạn hãy thử $2$ ví dụ nhỏ:

```maple
> ifactor(2^11-1);
                     (23) (89)
> ifactor(2^521-1);
(6864797660130609714981900799081393217269435300143305409394463459185543183397656052122559640661454554977296311391480858037121987999716643812574028291115057151)
```

## Thí dụ 4
Fecma khẳng định rằng $2^{2^n} + 1$ là số nguyên tố với mọi $n$. Điều này đúng với $n = 0, 1, 2, 3, 4$. Tuy nhiên, năm 1732 Euler chỉ ra với $n = 5$ thì số Fecma là hợp số. Euler chắc cũng khá vất vả để tìm ra điều này, còn chúng ta thì chỉ cần chớp mắt một cái là thấy ngay:

```maple
> ifactor(2^(2^5)+1);
                  (641) (6700417)
```

Nhờ MAPLE ta còn biết với $n = 6$ thì số Fecma cũng là hợp số:

```maple
> ifactor(2^(2^6)+1);
              (67280421310721) (274177)
```

Số nguyên tố Fecma quan trọng vì nó liên quan đến bài toán dựng đa giác đều nội tiếp đường tròn.

## Thí dụ 5
Việc phân tích ra thừa số nguyên tố có thể trợ giúp chúng ta rất nhiều trong khi giải các bài tập liên quan đến số tự nhiên. Khi các số cần phân tích ra thừa số được cho bởi công thức thì ta có thể sử dụng cách định nghĩa hàm số để phân tích hàng loạt các số ra thừa số nguyên tố.

Tam thức Euler $n^2 + n + 41$ nhận các giá trị nguyên tố khác nhau với $n = 0, 1, \dots, 39$ và là hợp số khi $n = 40$. Trước tiên ta định nghĩa hàm $f$ bằng lệnh:

```maple
> f := n -> n^2 + n + 41;
                  f := n -> n^2 + n + 41
```

và phân tích $f(n)$ ra thừa số với mọi giá trị của $n$, thí dụ:

```maple
> ifactor(f(39));
                       (1601)
> ifactor(f(40));
                       (41)^2
> ifactor(f(41));
                      (41) (43)
```

Bằng một lệnh `ifactor(f(n))` như trên, máy sẽ cho kết quả: khi $n$ thay đổi từ $0$ đến $100$ thì chỉ có $14$ hợp số là: $f(40), f(41), f(44), f(49), f(56), f(65), f(76), f(81), f(82), f(84), f(87), f(89), f(91), f(96)$, các $f(n)$ còn lại đều là số nguyên tố. Thật là một đa thức hiếm! Một "của hiếm" nữa là: đa thức $n^2 - 79n + 1601$ nhận các giá trị nguyên tố (không phải tất cả khác nhau) với $n = 0, 1, \dots, 79$ và là hợp số khi $n = 80$. Bạn hãy tự kiểm tra điều này.

Các ví dụ trên cho thấy: chỉ bằng một lệnh `ifactor`, và chỉ mất vài phút, bạn có thể kiểm tra được khá nhiều các giả thuyết hay về số nguyên tố. Nếu bạn kiên nhẫn hơn, chắc rằng bạn tìm thấy nhiều điều thú vị nữa. Chúc bạn thành công!

*LTS: Nhắn bạn Nguyễn Đình Đông, 120 Trần Phú, Long Khánh, Đồng Nai và các bạn có nhu cầu được cung cấp chương trình MAPLE: Hãy liên hệ với các tác giả theo địa chỉ Viện Toán học Việt Nam, hộp thư 631, Bờ Hồ, Hà Nội.*
