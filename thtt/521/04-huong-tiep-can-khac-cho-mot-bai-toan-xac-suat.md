---
layout: thtt_article
title: "Hướng tiếp cận khác cho một bài toán xác suất"
slug: "04-huong-tiep-can-khac-cho-mot-bai-toan-xac-suat"
section: "Phương pháp giải toán"
author: "Vũ Hồng Sơn (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 521
month: 11
year: 2020
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/521/04-huong-tiep-can-khac-cho-mot-bai-toan-xac-suat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/photos/sec-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Chúng ta xét bài toán quen thuộc sau:

**Bài toán 1.** *Xếp ngẫu nhiên $12$ học sinh, trong đó có đúng một bạn tên là Tân và đúng một bạn tên là Dương, vào hai bàn tròn, mỗi bàn $6$ học sinh. Tính xác suất để hai bạn Tân và Dương ngồi cạnh nhau.*

Thông thường, bài toán được giải như sau:

**Lời giải.**
- Số phần tử của không gian mẫu: Chọn $6$ bạn vào bàn thứ nhất, có $C_{12}^6$ cách. Mỗi bàn là xếp $6$ bạn ngồi quanh một bàn tròn, có $5!$ cách xếp, khi đó số cách xếp $12$ bạn vào $2$ bàn tròn (không gian mẫu) là $C_{12}^6 \cdot 5! \cdot 5!$ cách xếp.
- Tính số cách xếp $12$ bạn sao cho *Tân* và *Dương* ngồi cạnh nhau: Xếp *Tân* vào $1$ bàn, có $2$ cách. Cố định vị trí của *Tân*, xếp *Dương* ngồi cạnh có $2$ cách. Chọn $4$ bạn ngồi cùng bàn với *Tân* và *Dương* có $C_{10}^4$ cách, xếp $4$ bạn ngồi vào bàn có $4!$ cách. $6$ bạn còn lại ở bàn thứ hai có $5!$ cách.

Vậy xác suất cần tìm là
$$\frac{2 \cdot 2 \cdot C_{10}^4 \cdot 4! \cdot 5!}{C_{12}^6 \cdot 5! \cdot 5!} = \frac{2}{11}.$$

Ngoài lời giải trên, trong quá trình giảng dạy, tôi phát hiện ra nếu nhìn bài toán dưới một "con mắt" khác, ta có lời giải đơn giản hơn rất nhiều.

Trước hết chúng ta nên hiểu rõ, "xếp ngẫu nhiên $12$ bạn học sinh vào $2$ bàn tròn (mỗi bàn $6$ bạn)" là như thế nào?

Chúng ta có thể hiểu như thế này: Có $2$ cái bàn tròn, mỗi bàn xếp $6$ ghế, xếp ngẫu nhiên "từng bạn học sinh" vào $12$ chiếc ghế này, nghĩa là bạn đầu tiên xếp ngẫu nhiên $12$ ghế, bạn thứ hai xếp vào ngẫu nhiên $11$ ghế còn lại, ..., bạn cuối cùng xếp vào chiếc ghế còn lại duy nhất.

Có thể dễ dàng chứng minh được, việc xếp ngẫu nhiên như trên mọi bạn học sinh đều có xác suất ngồi vào mỗi chiếc ghế là như nhau $\left(\dfrac{1}{12}\right)$. Hay nói cách khác, nếu chúng ta thực hiện việc xếp ngẫu nhiên như trên, thứ tự xếp của $12$ bạn học sinh là không ảnh hưởng (không phụ thuộc bạn thứ nhất là ai, bạn thứ hai là ai ...). Cũng giống như trò chơi bốc thăm trúng thưởng, có $n$ chiếc phiếu mà trong đó có $m$ chiếc phiếu có quà được cho ngẫu nhiên từng người bốc, khi đó xác suất trúng thưởng của người bốc đầu tiên hay người bốc thứ $i$ đều là giống nhau.

Khi đã hiểu bản chất vấn đề, bài toán có thể giải quyết dễ dàng như sau:

Xếp bạn *Tân* đầu tiên vào $1$ chiếc ghế bất kì. Xếp bạn *Dương* thứ hai, bên cạnh bạn *Tân* có $2$ chiếc ghế (trong số $11$ chiếc ghế còn lại), như vậy xác suất để *Dương* ngồi vào $2$ trong $11$ chiếc ghế này là $\dfrac{2}{11}$.

Áp dụng phương pháp này, ta có thể giải nhiều bài toán tương tự như sau:

**Bài toán 2.** *Xếp ngẫu nhiên $12$ học sinh, trong đó có đúng một bạn tên là Tân và đúng một bạn tên là Dương, vào hai bàn tròn, mỗi bàn $6$ học sinh. Tính xác suất để hai bạn Tân và Dương ngồi cùng bàn.*

**Lời giải.** Xếp bạn *Tân* đầu tiên vào $1$ chiếc ghế bất kì. Xếp bạn *Dương* thứ hai, cùng bàn bạn *Tân* có $5$ chiếc ghế (trong số $11$ chiếc ghế còn lại), như vậy xác suất để *Dương* ngồi vào $5$ trong $11$ chiếc ghế này là $\dfrac{5}{11}$.

Phức tạp hơn, ta có bài toán sau:

**Bài toán 3.** *Xếp ngẫu nhiên $20$ học sinh, trong đó có đúng một bạn tên là Tân và đúng một bạn tên là Dương, vào ba bàn tròn, bàn thứ nhất $6$ học sinh, hai bàn còn lại mỗi bàn $7$ học sinh. Tính xác suất để hai bạn Tân và Dương ngồi cạnh nhau.*

**Hướng dẫn giải.** Nếu đếm theo cách thông thường, rất nhiều bạn học sinh sợ nhầm, nhưng với cách làm như trên lại rất đơn giản:

Xếp bạn *Tân* đầu tiên vào $1$ chiếc ghế bất kì. Xếp bạn *Dương* thứ hai, bên cạnh bạn *Tân* có $2$ chiếc ghế (trong số $19$ chiếc ghế còn lại), như vậy xác suất để *Dương* ngồi vào $2$ trong $19$ chiếc ghế này là $\dfrac{2}{19}$.

Nhiều bạn có thể đặt ra câu hỏi, bài toán này thì sẽ giải như thế nào?

**Bài toán 4.** *Xếp ngẫu nhiên $20$ học sinh, trong đó có đúng một bạn tên là Tân và đúng một bạn tên là Dương, vào ba bàn tròn, bàn thứ nhất $6$ học sinh, hai bàn còn lại mỗi bàn $7$ học sinh. Tính xác suất để hai bạn Tân và Dương ngồi cùng bàn.*

**Hướng dẫn giải.** Vẫn phương pháp tương tự, ta có thể giải như sau:

Xếp bạn *Tân* đầu tiên vào $1$ chiếc ghế bất kì, xác suất *Tân* ngồi vào bàn $6$ là $\dfrac{6}{20}$, bàn $7$ là $\dfrac{14}{20}$. Xếp bạn *Dương* thứ hai, nếu *Tân* ngồi bàn $6$ thì xác suất *Dương* ngồi cùng bàn *Tân* là $\dfrac{5}{19}$. Nếu *Tân* ngồi bàn $7$ thì xác suất *Dương* ngồi cùng bàn *Tân* là $\dfrac{6}{19}$. Áp dụng quy tắc cộng và nhân xác suất, xác suất để *Dương* ngồi cùng bàn với *Tân* là
$$\frac{6}{20} \cdot \frac{5}{19} + \frac{14}{20} \cdot \frac{6}{19} = \frac{3}{10}.$$

### Một số bài toán tương tự

**Bài toán 5** *(HSG Tỉnh Phú Thọ 2018 – 2019).* *Xếp ngẫu nhiên $12$ học sinh, trong đó có một học sinh lớp 12A, $5$ học sinh lớp 12B, $6$ học sinh lớp 12C vào hai bàn tròn, mỗi bàn $6$ học sinh. Tính xác suất để bạn học sinh lớp 12A ngồi giữa hai bạn lớp 12B.*

**Hướng dẫn giải.** Xếp bạn ở lớp 12A đầu tiên vào $1$ chiếc ghế bất kì, chiếc ghế bên trái chọn ngẫu nhiên $1$ bạn trong $11$ bạn còn lại, xác suất bạn đó ở lớp 12B là $\dfrac{5}{11}$. Chiếc ghế bên phải chọn ngẫu nhiên $1$ bạn trong $10$ bạn còn lại, xác suất bạn đó ở lớp 12B là $\dfrac{4}{10}$. Vậy xác suất để bạn lớp 12A ngồi giữa hai bạn lớp 12B là $\dfrac{5}{11} \cdot \dfrac{4}{10} = \dfrac{2}{11}$.

**Bài toán 6** *(Khảo sát Chuyên Hùng Vương năm học 2018 – 2019).* *Xếp ngẫu nhiên $12$ học sinh, trong đó có đúng một bạn tên là Tân và đúng một bạn tên là Dương, vào một bàn tròn, một bàn dài mỗi bàn $6$ học sinh. Tính xác suất để hai bạn Tân và Dương ngồi cạnh nhau.*

**Hướng dẫn giải.** Ta thấy sự khác của bài toán này là sự xuất hiện $2$ vị trí ngoài cùng của bàn dài, ở mỗi vị trí này chỉ có duy nhất $1$ vị trí ngồi cạnh, trong khi các vị trí khác con số này là $2$.

Xếp bạn *Tân* đầu tiên vào $1$ chiếc ghế bất kì, xác suất *Tân* ngồi vào đầu bàn dài là $\dfrac{2}{12}$, các vị trí còn lại là $\dfrac{10}{12}$. Xếp bạn *Dương* thứ hai, nếu *Tân* ngồi đầu bàn dài thì xác suất *Dương* ngồi cạnh *Tân* là $\dfrac{1}{11}$. Nếu *Tân* ngồi vị trí khác thì xác suất *Dương* ngồi cạnh *Tân* là $\dfrac{2}{11}$. Áp dụng quy tắc cộng và nhân xác suất, xác suất để *Dương* ngồi cạnh *Tân* là
$$\frac{2}{12} \cdot \frac{1}{11} + \frac{10}{12} \cdot \frac{2}{11} = \frac{1}{6}.$$

**Bài toán 7** *(Thi thử chuyên ĐH Vinh lần 1, năm học 2018 – 2019).* *Giải bóng chuyền quốc tế VTV Cup có $8$ đội tham gia, trong đó có hai đội Việt Nam. Ban tổ chức bốc thăm ngẫu nhiên để chia thành hai bảng đấu, mỗi bảng $4$ đội. Tính xác suất để hai đội của Việt Nam nằm ở hai bảng khác nhau.*

**Hướng dẫn giải.** Có $8$ vị trí ở $2$ bảng. Xếp ngẫu nhiên đội Việt Nam 1 đầu tiên vào $1$ bảng, xếp đội Việt Nam 2 thứ hai, khi đó ở bảng còn lại (khác bảng của Việt Nam 1) có $4$ vị trí trong tổng số $7$ vị trí. Như vậy xác suất để đội Việt Nam 2 ở khác bảng Việt Nam 1 là $\dfrac{4}{7}$. Vậy xác suất hai đội VN ở hai bảng khác nhau là $\dfrac{4}{7}$.

**Bài toán 8.** *Giải bóng chuyền quốc tế VTV Cup có $9$ đội tham gia, trong đó có $3$ đội Việt Nam. Ban tổ chức bốc thăm ngẫu nhiên để chia thành $3$ bảng đấu, mỗi bảng $3$ đội. Tính xác suất để không có hai đội Việt Nam nào cùng bảng.*

**Hướng dẫn giải.** Có $9$ vị trí ở $3$ bảng. Xếp ngẫu nhiên đội Việt Nam 1 đầu tiên vào $1$ bảng, xếp đội Việt Nam 2 thứ hai, khi đó ở $2$ bảng còn lại (khác bảng của Việt Nam 1) có $6$ vị trí trong tổng số $8$ vị trí. Như vậy xác suất để đội Việt Nam 2 ở khác bảng Việt Nam 1 là $\dfrac{6}{8}$. Xếp đội Việt Nam 3 thứ ba, khi đó ở bảng đấu duy nhất không có hai đội Việt Nam, có $3$ trong tổng số $7$ vị trí còn lại. Như vậy xác suất để đội Việt Nam 3 ở khác bảng với đội Việt Nam 2 và đội Việt Nam 1 là $\dfrac{3}{7}$. Vậy xác suất $3$ đội Việt Nam ở $3$ bảng khác nhau là $\dfrac{6}{8} \cdot \dfrac{3}{7} = \dfrac{9}{28}$.

**Bài toán 9.** *Giải AFF Cup có $11$ đội bóng tham dự, trong đó có đội Việt Nam và Thái Lan. Ban tổ chức chia ngẫu nhiên $11$ đội vào hai bảng (một bảng $5$ đội, một bảng $6$ đội). Tính xác suất Việt Nam và Thái Lan ở hai bảng khác nhau.*

**Đáp số:** $\dfrac{5}{11} \cdot \dfrac{6}{10} + \dfrac{6}{11} \cdot \dfrac{5}{10} = \dfrac{6}{11}$.

**Bài toán 10** *(Đề minh họa toán 2019).* *Có hai dãy ghế đối diện nhau, mỗi dãy có ba ghế. Xếp ngẫu nhiên $6$ học sinh, gồm $3$ nam và $3$ nữ, ngồi vào hai dãy ghế đó sao cho mỗi ghế có đúng một học sinh ngồi. Tính xác suất để mỗi học sinh nam đều ngồi đối diện với một học sinh nữ.*

**Hướng dẫn giải.** Xếp ngẫu nhiên $3$ bạn nam trước. Mỗi bạn nam ngồi đối diện với một bạn nữ khi và chỉ khi không có $2$ bạn nam nào ngồi đối diện nhau.

Xếp bạn nam đầu tiên vào $1$ ghế. Xếp bạn nam thứ hai vào $5$ chiếc ghế còn lại, xác suất để bạn nam thứ hai không ngồi đối diện với nam thứ nhất là $\dfrac{4}{5}$. Xếp bạn nam thứ ba vào $4$ chiếc ghế còn lại, xác suất để bạn nam thứ ba không ngồi đối diện với nam thứ nhất và bạn nam thứ hai là $\dfrac{2}{4}$.

Vậy xác suất cần tìm là $\dfrac{4}{5} \cdot \dfrac{2}{4} = \dfrac{2}{5}$.

**Kết luận.** Ta có thể nhận thấy cách giải trên tỏ ra vượt trội với một số bài toán, nhưng không phải vạn năng. Do đó ta nên tìm hướng giải phù hợp với từng bài toán cụ thể, không nên quá phụ thuộc vào $1$ phương pháp. Tuy nhiên qua cách giải này, hi vọng các bạn học sinh có thêm một phương án tiếp cận bài toán xác suất, cũng như hiểu thêm phần nào hai chữ "ngẫu nhiên".

Với phương pháp tương tự, các bạn học sinh cũng như các thầy cô có thể tự sáng tạo các bài toán tương tự với lời giải ngắn gọn và đơn giản.
