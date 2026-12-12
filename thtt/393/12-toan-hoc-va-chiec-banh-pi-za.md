---
layout: thtt_article
title: "Toán học và chiếc bánh pi-za"
slug: "12-toan-hoc-va-chiec-banh-pi-za"
section: "Toán học & đời sống"
author: "Phan Thanh Quang (sưu tầm, giới thiệu)"
issue: 393
month: "03"
year: 2010
magazine_pages: "28–29"
pages: "28–29"
lang: vi
permalink: /thtt/393/12-toan-hoc-va-chiec-banh-pi-za/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/photos/header-doi-song.webp' | relative_url }}" alt="Toán học và Đời sống">
</figure>

Hai nhà Toán học Hoa Kỳ Rick Mabry và Paul Deiermann đã bỏ ra 11 năm để nghiên cứu bài toán "Chia bánh pi-za (hình tròn) thành những phần bằng nhau".

*Nội dung bài toán:* Cắt bánh bằng những đường thẳng đồng quy tạo thành những góc kề liên tiếp bằng nhau. Nếu điểm đồng quy không trùng với tâm và không có đường nào đi qua tâm, thì các phần không bằng nhau. Trong trường hợp này nếu hai người lần lượt lấy những phần kề nhau thì họ có lượng bánh bằng nhau không? Người nào có lượng bánh lớn hơn?

Sơ bộ thấy nếu cắt bánh bằng một đường thẳng thì phần có chứa tâm sẽ lớn hơn. Nếu cắt bằng hai đường thẳng thì kết quả cũng vậy. Đây là trường hợp đặc biệt của ba quy tắc chung về "bài toán chia bánh pi-za" tạo thành "định lí bánh pi-za".

**Quy tắc 1.** *Nếu cắt bằng một số chẵn lần (lớn hơn $2$) đường thẳng đi qua một điểm cố định, thì bánh có thể được chia đều cho hai người nếu họ lần lượt lấy những phần kề nhau.*

Kết quả này đã được L.J. Upton nghiên cứu lần đầu năm 1967. Ông yêu cầu người quan tâm đến bài toán thấy rằng bánh bị cắt bởi $4$ đường thẳng thành $8$ phần có thể chia đều cho $2$ người. Lời giải tổng quát cho một số lần chẵn lớn hơn $4$, sau đó được tìm ra năm 1968, trả lời cho thách thức do Upton nêu ra. Dựa vào những phép tính đại số cơ bản, lời giải cho biết diện tích chính xác của các phần, và bánh có thể chia đều cho hai người.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/figures/12-dinh-li-banh-pizza.svg' | relative_url }}" alt="Minh họa định lí bánh pi-za với 1 đường qua tâm và 4, 3, 5 đường không qua tâm">
  <figcaption>Minh họa các trường hợp cắt bánh pi-za: có đường qua tâm, số đường chẵn ($4$), số đường dạng $4k+3$ ($3$), và số đường dạng $4k+1$ ($5$)</figcaption>
</figure>

| Trường hợp | Số đường cắt | Kết quả so sánh giữa A và B |
|---|---|---|
| Đường cắt qua tâm | Có $1$ đường cắt qua tâm | Nếu có một đường qua tâm lượng bánh của A bằng của B. |
| Đường cắt không qua tâm | Có $4$ đường cắt | Lượng bánh của A bằng của B (đúng với mọi số chẵn $\ne 2$ đường). |
| Đường cắt không qua tâm | Có $3$ đường cắt | Lượng của A nhiều hơn B nếu A lấy phần chứa tâm (đúng với $7, 11, 15, \dots, 4k+3$ đường). |
| Đường cắt không qua tâm | Có $5$ đường cắt | Lượng của A nhiều hơn lượng của B nếu A nhường phần chứa tâm cho B (đúng với $9, 13, 17, \dots, 4k+1$ đường). |

Nhưng sự việc trở nên phức tạp khi bánh được cắt một số lẻ lần. Theo định lí về bánh pi-za:

**Quy tắc 2.** *Nếu bánh được cắt bởi $3, 7, 11, 15\dots$ đường (tổng quát $4k + 3$ đường) mà không đường nào qua tâm, thì người chiếm phần chứa tâm của bánh có lượng bánh nhiều hơn.*

**Quy tắc 3.** *Nếu cắt thành $5, 9, 13, 17\dots$ đường (tổng quát $4k + 1$ đường) mà không có đường nào qua tâm thì người chiếm phần chứa tâm có lượng bánh nhỏ hơn.*

Phép chứng minh điều này khá khó. Mãi đến gần đây Mabry và Deiermann mới giải quyết nổi việc chứng minh cho mọi khả năng.

Deiermann đã nhanh chóng tìm được lời giải cho bài toán bánh cắt bởi $3$ đường thành $6$ phần — "một trong những lời giải thông minh nhất mà tôi chưa từng thấy", Mabry nhớ lại. Tiếp theo hai nhà toán học đã chứng minh thành công cho trường hợp $10$ phần. Sau đó họ đã chứng tỏ rằng kết quả của trường hợp cắt bằng $3$ đường cũng giống như kết quả của cách cắt bằng $7$ đường. Đó là người lấy phần có chứa tâm có lượng bánh nhiều hơn. Trên đà thắng lợi hai nhà toán học nghĩ rằng mình đã phát minh một kĩ thuật cho phép xác định một lần cho tất cả mọi trường hợp xảy ra được bằng cách so sánh diện tích các hình đối đỉnh, và cộng các hiệu số. Về nguyên tắc, kĩ thuật là đơn giản. Về thực hành thì cực kì khó để tìm lời giải bao gồm hết mọi số lẻ nhát cắt.

Hai ông thử áp dụng hình học để đơn giản hóa bài toán, nhưng tiếc thay, bài toán lại đòi hỏi những phép tính phức tạp. Dù hai ông chấp nhận một sự đánh giá chưa chính xác, nhưng cũng bó tay không biết ai có lượng bánh lớn hơn.

Hai ông đã sử dụng các chương trình máy tính để thử lại kết quả, nhưng chỉ đến khi bỏ qua các phương tiện kĩ thuật họ mới có được một cách nhìn rõ ràng bài toán. Họ đã thành công trong việc mô hình hóa lại những phép tính đại số để có được một công thức "đẹp" hơn và dễ sử dụng hơn. Sau đó hai ông còn viện đến Giải tích Tổ hợp, một lĩnh vực toán thuần túy xử lí trên tập hợp số rời rạc để giải quyết bài toán. Năm 1999 hai ông mới công bố kết quả nghiên cứu bài toán đề ra từ 1979. Kết quả về "định lí bánh pi-za" có mở ra con đường giải quyết các bài toán thực tế khác không? Chưa chắc! Chính họ cũng thừa nhận: Có nhiều khi các nhà toán học lao vào giải quyết những bài toán hóc búa do mê say vẻ đẹp của nó, mà cũng không biết kết quả sẽ được áp dụng vào việc gì. Ví dụ như bài toán "đường cong Peano" do nhà toán học Ý Giuseppe Peano đề ra năm 1890, mãi đến một thế kỉ sau mới tìm thấy áp dụng của nó trong Cấu trúc sinh học, Kinh tế và Khí tượng.

*(Nguồn: Courrier International số 20/1/2010)*
